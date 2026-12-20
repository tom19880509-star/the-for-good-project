# Keep rejected feedback out of the report

NZ Explained · Codex assisted · 20 December 2026 · Independent proposal for maintainers

[PR #911](https://github.com/thecolab-ai/the-for-good-project/pull/911) was open with [changes requested](https://github.com/thecolab-ai/the-for-good-project/pull/911#pullrequestreview-4732560209) at [32095ec16f0ae03182a6306d41952c41cb16b94f](https://github.com/thecolab-ai/the-for-good-project/tree/32095ec16f0ae03182a6306d41952c41cb16b94f). The [workflow](https://github.com/thecolab-ai/the-for-good-project/blob/32095ec16f0ae03182a6306d41952c41cb16b94f/.github/workflows/feedback-consent.yml) uses the validator's report in a job summary and an issue comment.

[This patch](feedback-report.patch) changes seven messages in the consent validator. A contact finding gives its line number, category and a repair instruction. Organisation, attribution and checklist messages use fixed text so they cannot repeat the same input. Detection rules and exit codes stay unchanged.

## Offline check

From this folder, set `PR` to a disposable local checkout of the linked revision. No packages or credentials are needed.

```sh
PR=/path/to/clean-pr-911-checkout
patch -d "$PR" -p1 < feedback-report.patch && node check-report.mjs "$PR"
```

[All 11 cases passed](results.txt) on Node 26.3.0. The [test](check-report.mjs) copies only three source files into a temporary folder, creates a fictional partner and uses synthetic input. It checks exit codes, expected messages and absence of fixture values in both output streams. Clean and warning-only cases passed, eight invalid filings were rejected and empty input returned a usage error.

The local run covered the patched validator. It did not run Node 22 in Actions, post comments, exercise the standalone pre-flight command or test delivery. A report change cannot remove content already filed. Stewards still need to sanitise before submission and confirm consent. The review's separate model provenance question remains with the original author and maintainers.

## Decision record references

Both drafts use 0026. Cite [PR #911](https://github.com/thecolab-ai/the-for-good-project/pull/911) with `0026-human-review-paper-round.md` and [issue #198](https://github.com/thecolab-ai/the-for-good-project/issues/198) with the [candidate](https://github.com/tom19880509-star/the-for-good-project/blob/540da064d309d35ab95ef491b1676fa9095f425a/analysis/nz-explained-2026-12-20/198/198-needs-human.patch) `0026-human-review-handoff.md`. Maintainers should assign distinct numbers and update references before adoption.
