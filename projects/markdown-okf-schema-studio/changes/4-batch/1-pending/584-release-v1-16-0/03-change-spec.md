# Release v1.16.0

## Goal

A release pull request for version 1.16.0 on top of the batch's stack, ready for the owner to merge on the morning of 2026-12-10, with the long CI green at its head.

## Procedure

`.agents/guidelines/release-process.guidelines.md`, section "The version PR on top of a stack", with "How to Release" of `CONTRIBUTING.md`. Version 1.16.0. Release notes and announcement by the guideline's rules; the PR body carries both, rendered. A performance gain gets a highlight with its figures. No diagram; no feature clip; screenshots only, no image showing a user name or a home folder.

## Gate

The heavy run (`gh workflow run ci.yml --ref <top branch> -f heavy=true`) at the head of the version PR: every `integration`, `acceptance`, `stress` and `perf` job green, each job read (a red stress does not turn the run red). A flake is re-run once; red twice counts as red and is reported with its logs.

## Owner

The owner reviews the release notes and the announcement in the PR body, and merges (`gh stack merge <version PR> --rebase`). Nothing is merged, tagged or published without the owner's word.
