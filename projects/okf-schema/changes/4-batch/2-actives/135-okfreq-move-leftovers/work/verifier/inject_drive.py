"""Add a finding on a drive W: to what validate_requirements returns, then run okfreq."""

from okf_schema.okfreq import cli, core

FINDING = r"W:\bundle\tiers\a.md: missing title"
real = core.validate_requirements


def with_drive_finding(*args, **kwargs):
    return [*real(*args, **kwargs), FINDING]


core.validate_requirements = with_drive_finding
cli.validate_requirements = with_drive_finding
cli.okfreq(prog_name="okfreq")
