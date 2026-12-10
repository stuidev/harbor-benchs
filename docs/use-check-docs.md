# Check documentation

Review the documents using their templates; do not repeat template rules here. Report findings before making changes.

## General checks

1. Check that all documents are in English.
2. Check that links resolve and supporting documents are indexed.
3. Check that references between `use-*` guides use the destination's exact title in brackets, without direct links or filename identifiers.
4. Check consistency across related documents and verify reported data against original evidence.

## Check harness report

1. Check that all 12 task directories contain their reports and selected evidence.
2. Review `bench.md` using [Benchmark report example] and task reports using [Task report example].
3. Check that supporting documents and evidence are reachable from the execution report.

## Check bench report

1. Review `leaderboard.md` using [Leaderboard report template].
2. Check that each compared execution is linked and agrees with its execution report.

## Report findings

1. List documents reviewed, failed checks, and unavailable evidence.
2. Do not edit or publish without authorization. After authorized edits, run `git diff --check` and leave changes uncommitted unless separately authorized.
