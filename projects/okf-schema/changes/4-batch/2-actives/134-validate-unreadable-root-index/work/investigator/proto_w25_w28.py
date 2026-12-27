"""Throwaway pytest plugin: a rough prototype of W25-W28, patched into the validator.

Used only to list the tests and shipped bundles that would newly get a code. Not the design.
"""

import re

from ruamel.yaml.error import YAMLError

from okf_schema import validator as v
from okf_schema._internal import utils
from okf_schema._internal.yaml import extract_frontmatter, make_yaml

NEW = {"W25", "W26", "W27", "W28"}
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,}).*?(?:^ {0,3}\1[`~]*\s*$|\Z)", re.M | re.S)
_COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.S)
_HEADING = re.compile(r"(?:^ {0,3}#{1,6}(?:\s|$)|^ {0,3}(?=\S)[^\n]*\n {0,3}(?:=+|-+)\s*$)", re.M)
_LINK = re.compile(r"\]\(|\]\[|^ {0,3}\[[^\]]+\]:|<https?://|<a\s[^>]*href", re.M | re.I)


def _plain(body):
    return _COMMENT.sub("", _FENCE.sub("", body))


def _w26(path, text, report):
    if not text.startswith("---"):
        return
    lines = text.split("\n")
    end = next((i for i, l in enumerate(lines[1:], 1) if l.startswith("---")), None)
    if end is None:
        return
    for i in (0, end):
        if lines[i].rstrip("\r") != "---":
            report.add_warning("W26", f"{path} line {i + 1}", path)


_orig_index, _orig_log = v.validate_index, v.validate_log
_orig_doc, _orig_version = v._validate_document, v._report_unknown_version


def validate_index(path, report, bundle_root):
    _orig_index(path, report, bundle_root)
    text = path.read_text(encoding="utf-8")
    fm, body = extract_frontmatter(text)
    if path.parent.resolve() == bundle_root.resolve():
        _w26(path, text, report)
    body = _plain(body)
    match = _HEADING.search(body)
    if match and _LINK.search(body, match.start()):
        return
    if any(utils.is_concept_file(p) for p in utils.collect_markdown_files(path.parent)):
        report.add_warning("W27", f"{path} no section of links", path)


def validate_log(path, report, bundle_root=None):
    _orig_log(path, report, bundle_root)
    text = path.read_text(encoding="utf-8")
    body = _plain(extract_frontmatter(text)[1])
    lines = [l for l in body.split("\n") if l.strip()]
    has_text = any(not re.match(r" {0,3}#|\s*(=+|-+)\s*$", l) for l in lines)
    dated = re.search(
        r"^ {0,3}(?:#{1,6}\s+\d{4}-\d\d-\d\d\s*#*\s*$|\d{4}-\d\d-\d\d\s*\n {0,3}(?:=+|-+)\s*$)",
        body,
        re.M,
    )
    if has_text and not dated and not any(f.code == "W5" for f in v.log_heading_findings(path)):
        report.add_warning("W28", f"{path} no date heading", path)


def _validate_document(path, text, report, **kwargs):
    _w26(path, text, report)
    _orig_doc(path, text, report, **kwargs)


def _report_unknown_version(report, bundle_root, version):
    _orig_version(report, bundle_root, version)
    if bundle_root is None or not (bundle_root / "index.md").is_file():
        return
    index = bundle_root / "index.md"
    data = index.read_bytes()
    if data.startswith(b"\xef\xbb\xbf---"):
        report.add_warning("W25", f"{index} byte order mark", index)
        return
    fm, _ = extract_frontmatter(data.decode("utf-8", "replace").replace("\r\n", "\n"))
    if fm is None:
        return
    try:
        loaded = make_yaml().load(fm)
    except (YAMLError, ValueError):
        report.add_warning("W25", f"{index} unreadable", index)
        return
    if loaded is not None and not isinstance(loaded, dict):
        report.add_warning("W25", f"{index} not a mapping", index)


class _Exempt:
    def __ne__(self, code):
        return code not in NEW | {"W19"}


def pytest_configure(config):
    v.validate_index, v.validate_log = validate_index, validate_log
    v._validate_document = _validate_document
    v._report_unknown_version = _report_unknown_version
    from okf_schema.okfkb import cli as kbcli
    from okf_schema.okfreq import core

    kbcli.NOT_A_CONCEPT_CODE = _Exempt()
    core._OKF_IGNORED_CODES = core._OKF_IGNORED_CODES | {"W27"}
