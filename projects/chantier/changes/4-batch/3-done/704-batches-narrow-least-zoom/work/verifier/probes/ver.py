# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49", "pillow"]
# ///
"""CR-704 Verifier: the Batches page, driven in Chromium on a made-up surface with fictional names.

    uv run --script ver.py --checkout <tree> --surface main|dense|two|one --probe <file.py> --out <dir>

The board is started by `scripts/docs_screenshots.py` of the checkout (fixed clock, made-up paths).
The throwaway surface is made under the CR's `work/scratch/t` and removed at the end.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import shutil
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
TMP = HERE.parent.parent / "scratch" / "t"
NOW = "2026-06-18T10:30:00Z"

MEASURE = r"""() => {
  const q = (s, r = document) => [...r.querySelectorAll(s)];
  const R = (e) => e.getBoundingClientRect();
  const n = (x) => Math.round(x * 10) / 10;
  const box = document.querySelector('.batches .gbox');
  const b = R(box);
  const left = b.left + box.clientLeft, right = left + box.clientWidth;
  const boxBottom = b.top + box.clientTop + box.clientHeight;
  const cols = q('.bcol', box);
  const heads = q('.bhd', box);
  const headBottom = Math.max(...heads.map((h) => R(h).bottom));
  const inView = cols.filter((c) => R(c).right > left + 1 && R(c).left < right - 1);
  const nodes = q('.node', box);
  const bad = { icon: [], number: [], line: [], half: [], title: [], hyph: [], side: [], under: [], edges: [], head: [], count: [] };
  let maxLines = 0, bursts = 0, burstSeen = 0, chipSeen = 0, chipAfterIcon = 0;
  for (const node of nodes) {
    const col = node.closest('.bcol'), id = col.dataset.col + ':' + node.dataset.id;
    const c = R(col), k = R(node);
    bad.side.push(Math.abs((k.left - c.left) - (c.right - k.right)) > 1 ? id + ' ' + n(k.left - c.left) + '/' + n(c.right - k.right) : null);
    const row = R(node.querySelector('.card-top'));
    const sb = node.querySelector('.card-top .sb'), num = node.querySelector('.card-top .tag.cr');
    const s = R(sb), m = R(num);
    if (s.left < k.left - 0.5 || s.right > k.right + 0.5 || s.left < row.left - 0.5 || s.right > row.right + 0.5 || s.top < row.top - 0.5 || s.bottom > row.bottom + 0.5 || s.width < 8) bad.icon.push(id);
    if (m.left < row.left - 0.5 || m.right > row.right + 0.5 || m.right > k.right + 0.5 || num.scrollWidth > num.clientWidth + 1) bad.number.push(id);
    if (Math.abs((s.top + s.height / 2) - (m.top + m.height / 2)) > 3) bad.line.push(id);
    for (const e of node.querySelectorAll('.card-top > *')) {
      const r = R(e);
      if (!r.width || !r.height) continue;
      const onRow = r.top < row.bottom - 1;
      // a thing of the top row is shown whole, or cut off whole below the row, or an ellipsis
      if (onRow && (r.right > row.right + 0.5 || r.bottom > row.bottom + 1.5)) bad.half.push(id + ' ' + e.className);
      if (e.classList.contains('spark')) { bursts++; if (onRow) burstSeen++; }
      if ([...e.classList].some((x) => x.startsWith('pri-')) && onRow && getComputedStyle(e).display !== 'none') { chipSeen++; if (r.left > s.left) chipAfterIcon++; }
    }
    const t = node.querySelector('.card-title'), cs = getComputedStyle(t);
    const lines = Math.round(R(t).height / parseFloat(cs.lineHeight));
    maxLines = Math.max(maxLines, lines);
    if (lines > 3 || t.scrollWidth > t.clientWidth + 1) bad.title.push(id + ' lines=' + lines + ' sw=' + t.scrollWidth + '/' + t.clientWidth);
    if (cs.hyphens !== 'none' && cs.hyphens !== 'manual') bad.hyph.push(id + ' ' + cs.hyphens);
    if (k.top < headBottom - 0.5 && k.bottom > headBottom + 0.5) bad.under.push(id + ' ' + n(headBottom - k.top) + 'px');
  }
  for (const col of cols) {
    const c = R(col);
    for (const e of col.querySelectorAll('svg.edges path, svg.edges circle')) {
      if (e.closest('defs')) continue;
      const r = R(e);
      if (!r.width && !r.height) continue;
      if (r.left < c.left - 0.5 || r.right > c.right + 0.5) bad.edges.push(col.dataset.col + ' ' + (e.getAttribute('class') || e.tagName) + ' ' + n(r.right - c.right));
    }
  }
  const headInfo = heads.map((h) => {
    const a = h.querySelector('a.btitle'), mark = a.querySelector('.mark') ?? a.firstElementChild;
    const bpn = h.querySelector('.bpn'), bbn = h.querySelector('.bbn'), facts = h.querySelector('.bfacts');
    const fig = h.querySelector('.bfig'), word = h.querySelector('.bword'), count = h.querySelector('.bcount');
    const H = R(h);
    const lineH = (e) => parseFloat(getComputedStyle(e).lineHeight) || 20;
    const info = {
      project: h.closest('.bcol').dataset.col, height: n(H.height),
      markSize: n(R(mark).width), markBeforeName: R(mark).right <= R(bpn).left + 0.5 && Math.abs((R(mark).top + R(mark).height / 2) - (R(bpn).top + R(bpn).height / 2)) <= 3,
      lines: [n(R(bpn).top - H.top), n(R(bbn).top - H.top), n(R(facts).top - H.top)],
      nameOneLine: R(bpn).height < 1.5 * lineH(bpn) + 1, nameCut: bpn.scrollWidth > bpn.clientWidth, ellipsis: getComputedStyle(bpn).textOverflow,
      title: a.getAttribute('title'),
      factsH: n(R(facts).height),
    };
    if (fig) {
      const f = R(fig), cnt = R(count), w = R(word);
      info.fig = fig.textContent;
      info.figWhole = f.left >= H.left - 0.5 && f.right <= Math.min(H.right, R(facts).right) + 0.5 && f.right <= cnt.right + 0.5 && f.height < 1.5 * lineH(fig);
      info.word = w.top >= cnt.bottom - 1 ? 'cut-off' : (w.right <= Math.min(cnt.right, R(facts).right) + 0.5 ? 'shown' : 'PARTLY');
    }
    info.otherCut = ['.bst', '.bstw', '.bspend'].filter((sel) => {
      const e = h.querySelector(sel); if (!e) return false;
      const r = R(e);
      return r.width > 0 && (r.right > R(facts).right + 0.5 || r.right > H.right + 0.5);
    });
    return info;
  });
  const region = { top: headBottom, bottom: boxBottom };
  const bands = Object.fromEntries(['finished', 'progress', 'coming'].map((k) => {
    const tops = q(`.band[data-band="${k}"]`, box).map((x) => R(x).top);
    return [k, n(Math.max(...tops) - Math.min(...tops))];
  }));
  const p = R(q('.band[data-band="progress"]', box)[0]);
  const perCol = inView.map((c) => {
    const vis = q('.node', c).filter((x) => R(x).bottom > region.top + 4 && R(x).top < region.bottom - 4).length;
    return c.dataset.col + ':' + vis + '/' + q('.node', c).length;
  });
  for (const k of Object.keys(bad)) bad[k] = bad[k].filter(Boolean);
  const l = document.querySelector('.glegend'), btn = document.querySelector('[data-legend]'), more = document.querySelector('.gmore');
  return {
    win: innerWidth, box: box.clientWidth, scrollLeft: n(box.scrollLeft), scrollTop: n(box.scrollTop), maxTop: box.scrollHeight - box.clientHeight,
    widths: cols.map((c) => n(R(c).width)), inView: inView.length,
    cut: inView.filter((c) => R(c).left < left - 1 || R(c).right > right + 1).map((c) => c.dataset.col),
    sumInView: n(inView.reduce((a, c) => a + R(c).width, 0)),
    zoom: Object.fromEntries(q('[data-zoom]').map((z) => [z.dataset.zoom, z.disabled ? 'off' : 'on'])),
    z: new URLSearchParams(location.search).get('z') ?? (location.hash.match(/[?&]z=([^&]*)/)?.[1] ?? null),
    stored: localStorage.getItem('chantier.batchGraphWidthMany'),
    headH: [...new Set(headInfo.map((h) => h.height))], heads: headInfo,
    bands, progressMidOff: n((p.top + p.bottom) / 2 - (region.top + region.bottom) / 2), view: n(region.bottom - region.top),
    progressVisible: n(Math.min(p.bottom, region.bottom) - Math.max(p.top, region.top)),
    cards: nodes.length, maxLines, bursts, burstSeen, chipSeen, chipAfterIcon, perCol, bad,
    legend: { shown: !!l && l.offsetParent !== null, expanded: btn?.getAttribute('aria-expanded') ?? null, tag: btn?.tagName ?? null,
      text: btn?.textContent ?? null, moreShown: !!more && more.offsetParent !== null,
      dots: q('.gdots i').map((d) => d.classList.contains('on') ? '1' : '0').join(''),
      swipe: document.querySelector('.gswipe')?.textContent ?? null,
      recentre: q('[data-recentre]').some((e) => e.offsetParent !== null) },
    sideScroll: document.documentElement.scrollWidth > innerWidth,
  };
}"""


def load_ds(checkout: Path):
    spec = importlib.util.spec_from_file_location("docs_screenshots", checkout / "scripts" / "docs_screenshots.py")
    ds = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ds)
    ds.Cfg.root = checkout
    ds.Cfg.demo = checkout / "docs" / "demo"
    return ds


def cr(n, title, status, *, after=(), updated="2026-06-18T08:00:00Z"):
    slug = "-".join("".join(c if c.isalnum() else " " for c in title.lower()).split())[:8].strip("-")
    folder = {"merged": "3-done", "queued": "1-pending"}.get(status, "2-actives")
    row = {
        "id": f"CR-{n}", "title": title, "kind": "change", "status": status, "order": n,
        "path": f"4-batch/{folder}/{n}-{slug}", "specification": "03-change-spec.md",
        "round": 0 if status == "queued" else 1, "agent": None,
        "pr": None if status in ("queued", "working") else f"https://github.com/example/demo/pull/{n}",
        "head": None, "branch": f"chantier/b/cr-{n}", "worktree": f"/work/demo.worktrees/CR-{n}",
        "notes": [], "updated": updated, "after": [f"CR-{a}" for a in after],
        "blocked_reason": "question: keep the old endpoint?" if status == "blocked" else None,
        "cost_usd": None if status == "queued" else 3.45,
    }
    if status == "merged":
        row["merged_at"] = updated
    return row


def docs_rows():
    return [
        cr(100, "Keep the reading position when a page of the manual is reloaded", "merged"),
        cr(101, "Search results show the section they come from", "blocked", updated="2026-06-18T10:25:00Z"),
        cr(102, "Version picker in the header of every page", "working"),
    ]


def design_rows():
    rows = [cr(200 + i, f"Token pass on the button family, step {i}", "merged",
               after=(200 + i - 1,) if i in (5, 40, 61) else ()) for i in range(62)]
    rows += [
        cr(314, "Colour roles: the whole journey of a theme, end to end", "ready", after=(261,),
           updated="2026-06-18T10:24:00Z"),
        cr(317, "Upgrade the icon set and the internationalisation of labels", "working", after=(314,)),
        cr(320, "Hide technical metadata", "working", after=(314,)),
        cr(321, "Keep the spacing scale of the forms stable", "working", after=(317,)),
        cr(322, "Supercalifragilisticexpialidocious_configuration_identifier", "working"),
        cr(1323, "Read the theme once", "working", after=(320,)),
    ]
    rows += [cr(330 + i, f"Queued work item number {i} with a title long enough to wrap", "queued",
                after=(321,) if i < 3 else (330 + i - 1,) if i % 4 == 0 else ()) for i in range(16)]
    return rows


MAIN = [
    ("docs-portal", "batch-04", "running", docs_rows),
    ("design-system-tokens", "batch-16", "running", design_rows),
    ("shop-api", "batch-05", "running", lambda: [
        cr(438, "orders export --incremental and check the whole price list", "working")]),
    ("mobile-app", "batch-01", "paused", lambda: [cr(12, "Scanner: photo-library picker", "merged")]),
    ("invoice-exporter-with-a-long-name", "batch-02", "running", lambda: [
        cr(21, "Import the ledgers", "merged"),
        cr(22, "Read the original dates", "merged"),
        cr(23, "Deduplicate the invoices", "ready", after=(21,), updated="2026-06-18T10:26:00Z"),
        cr(24, "Resume an interrupted export", "working", after=(23,)),
        cr(25, "Show the progress of the export", "queued", after=(24,)),
    ]),
    ("status-page", "batch-03", "running", lambda: [
        cr(41, "Incident timeline follows the timezone of the reader", "merged"),
        cr(44, "Webhooks retry with a back-off", "working"),
    ]),
]

TITLES = [
    "Short fix", "Hide the old banner", "Retry with a back-off when the gateway is slow",
    "Read the schema once", "Keep the match threshold of the full text search stable across releases",
    "Upgrade the parser", "Cache", "Show the delivery country on the order summary page",
    "Rename the settings screen and move its two advanced options under a fold",
]


def dense_rows(k):
    def make():
        rows = [cr(100 * k + i, TITLES[(i + k) % len(TITLES)], "merged") for i in range(3 + 2 * k)]
        rows += [cr(100 * k + 30 + i, TITLES[(i * (k + 2) + k) % len(TITLES)],
                    "working" if i % 3 else "ready", after=(100 * k + 30 + i - 2,) if i > 2 and i % 2 else ())
                 for i in range(7 + k)]
        rows += [cr(100 * k + 60 + i, TITLES[(i + 3 * k) % len(TITLES)], "queued") for i in range(4)]
        return rows
    return make


SURFACES = {
    "main": MAIN,
    "dense": [(p, f"batch-0{k}", "running", dense_rows(k)) for k, p in
              enumerate(("docs-portal", "design-system", "shop-api", "mobile-app", "status-page"), 1)],
    "two": [MAIN[0], MAIN[2]],
    "one": [MAIN[1]],
}


def make_project(surface: Path, pid: str, batch: str, state: str, rows: list) -> None:
    root = surface / "projects" / pid
    change = root / "changes" / "4-batch"
    for sub in ("1-pending", "2-actives", "3-done"):
        (change / sub).mkdir(parents=True, exist_ok=True)
    (root / "project.md").write_text(
        f"# {pid}\n\nA fictional project.\n\n- Remote: https://github.com/example/{pid}.git\n"
        "- Default branch: main\n- Archive in the PR: yes\n", encoding="utf-8")
    for row in rows:
        folder = root / "changes" / row["path"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "03-change-spec.md").write_text(f"# {row['title']}\n", encoding="utf-8")
    record = {
        "id": batch, "version": "0.9.0", "created": "2026-06-18T07:42:10Z", "status": state,
        "host": "claude", "mode": "parallel", "slots": 4, "budget_usd": 120.0, "spent_usd": 63.18,
        "unpriced": {}, "steering": "foreman", "heartbeat": "2026-06-18T10:28:40Z",
        "heartbeat_stopped": None,
        "settings": {"default_branch": "main", "remote": "origin", "max_rounds": 3},
        "orders": [], "asks": [], "crs": rows, "release": None,
    }
    (change / "batch.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    events = [{"t": "2026-06-18T07:42:10Z", "actor": "chief-of-staff", "kind": "open", "cr": None,
               "crs": [r["id"] for r in rows]}]
    for row in rows:
        if row["status"] == "queued":
            continue
        events.append({"t": "2026-06-18T07:55:00Z", "actor": "foreman", "kind": "take", "cr": row["id"]})
        if row["updated"] > "2026-06-18T10:20":
            events.append({"t": row["updated"], "actor": "driver", "kind": "round", "cr": row["id"],
                           "round": 1, "note": "round 1"})
    events.sort(key=lambda e: e["t"])
    (change / "events.jsonl").write_text("\n".join(json.dumps(e) for e in events) + "\n", encoding="utf-8")


class Run:
    def __init__(self, ds, browser, url, surface, out):
        self.ds, self.browser, self.url, self.surface, self.out = ds, browser, url, surface, out

    def context(self, w, h, lang="en", scale=None, mobile=None):
        phone = w < 480 if mobile is None else mobile
        ctx = self.browser.new_context(
            viewport={"width": w, "height": h}, locale="fr-FR" if lang == "fr" else "en-US",
            timezone_id="UTC", color_scheme="light", reduced_motion="reduce",
            device_scale_factor=scale or (2 if phone else 1), is_mobile=phone, has_touch=phone)
        ctx.clock.set_fixed_time(NOW)
        ctx.route_web_socket("**/api/v1/ws", self.ds.fix_board_socket)
        ctx.route("**/api/v1/call/board.get", self.ds.fix_board_call)
        return ctx

    def open(self, page, extra="", lang="en", project="*"):
        self.ds.Cfg.lang = lang
        self.ds.goto(page, self.url, "batches" + extra, project)
        page.wait_for_selector(".batches .bcol .graph .node")
        page.wait_for_function("() => document.querySelectorAll('.batches .bcol .graph').length === "
                               "document.querySelectorAll('.batches .bcol').length")
        self.ds.settle(page)
        page.wait_for_timeout(700)

    def m(self, page):
        return page.evaluate(MEASURE)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkout", type=Path, required=True)
    parser.add_argument("--surface", default="main")
    parser.add_argument("--probe", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=HERE / "out")
    args = parser.parse_args()
    ds = load_ds(args.checkout.resolve())
    TMP.mkdir(exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="v", dir=TMP))
    proc = None
    try:
        ds.set_scrub(work)
        surface = work / "surface"
        surface.mkdir()
        (surface / "AGENTS.md").write_text("# A made-up planning surface\n", encoding="utf-8")
        for pid, batch, state, rows in SURFACES[args.surface]:
            make_project(surface, pid, batch, state, rows())
        git = ("git", "-c", "core.autocrlf=false", "-c", "user.name=demo", "-c", "user.email=demo@example.com")
        ds.run(*git, "init", "-q", "-b", "main", cwd=surface)
        ds.run(*git, "add", "-A", cwd=surface)
        ds.run(*git, "commit", "-q", "-m", "demo", cwd=surface)
        origin = work / "origin.git"
        ds.run(*git, "init", "-q", "--bare", "-b", "main", str(origin))
        ds.run(*git, "remote", "add", "origin", str(origin), cwd=surface)
        ds.run(*git, "push", "-q", "-u", "origin", "main", cwd=surface)
        ds.run(*git, "remote", "set-head", "origin", "main", cwd=surface)
        home = work / "home"
        home.mkdir()
        proc, url = ds.start_board(surface, home)
        args.out.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            try:
                spec = importlib.util.spec_from_file_location("probe_mod", args.probe.resolve())
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                mod.probe(Run(ds, browser, url, surface, args.out.resolve()))
            finally:
                browser.close()
    finally:
        if proc is not None:
            ds.stop(proc)

        def writable(func, path, _exc):
            Path(path).chmod(0o700)
            func(path)

        shutil.rmtree(work, onexc=writable) if sys.version_info >= (3, 12) else shutil.rmtree(work, onerror=writable)
        print("removed", not work.exists())


if __name__ == "__main__":
    main()
