# #198 · Route governance decisions to a human maintainer

**Offline proposal for human review.** Prepared against [main at 3c659a7](https://github.com/thecolab-ai/the-for-good-project/commit/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4).
The patch is supplied for inspection. It has not been applied to the upstream repository.
A human maintainer should apply `review: human-only` to any implementing PR
and decide the proposed ADR. The [closure of #219](https://github.com/thecolab-ai/the-for-good-project/pull/219#issuecomment-4899112874)
also explains the project's same-repository submission route.

## What changes

[Issue #198](https://github.com/thecolab-ai/the-for-good-project/issues/198)
asks for a third verdict. At this revision the usage-limit guard recognises
`NEEDS_HUMAN`, but the actual verdict parser only recognises two outcomes.
[Review of #219](https://github.com/thecolab-ai/the-for-good-project/pull/219#pullrequestreview-4623993043)
identified a second problem. A reviewer can leave a comment even when the
final commit status write fails. A later worker needs to see that hand-off.

* Both review prompts reserve `NEEDS_HUMAN` for sound changes requiring
  ratification. The review body is posted as a plain PR comment. The linked
  issue stays where it is. This path never approves, requests changes,
  changes issue labels, dismisses a review or attempts a merge.
* The first line records the full reviewed head SHA. The review and merge
  scripts check all PR conversation pages for the exact non-author marker.
  This also protects against an old trusted approval in `merge_ready.sh`.
  A failed lookup defers processing. A failed comment reports an error,
  releases the claim and leaves the fleet verdict flag clear.
* The check remains unresolved. If writable, the existing claim's pending
  status gets the description “Awaiting human maintainer”, consistent with
  [ADR-0013](https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/docs/adr/0013-pipeline-guardrails.md).
  A denied final status write still leaves the comment in force. A generic
  pending status alone is ambiguous because claims and round caps use it too.
* The parser expects a standalone verdict on the final nonblank line of
  the review, with a transcript fallback when no verdict line was written.
  Unrecognised verdicts and conflicting explicit outcomes route to
  `NEEDS_WORK`. A missing review file retains the existing diagnostic retry.

## Apply and reproduce offline

From a clean checkout at the revision above, set `bundle` to this directory.
The first command checks applicability. The second modifies that checkout.

```sh
git apply --check --whitespace=error "$bundle/198-needs-human.patch"
git apply --whitespace=error "$bundle/198-needs-human.patch"
bash "$bundle/test-needs-human.sh" "$PWD"
```

The patch includes the scripts, automation guidance and proposed ADR-0026
in ADR-0008's lineage. Confirm the ADR number is still free before rebasing.
The test harness stays alongside the patch. It uses Bash, jq and standard
Unix tools. It copies three scripts into a temporary directory, removes their
entry points and runs the functions with local fixtures and a restricted PATH.
Git, GitHub, model execution, claims after the initial denial test and
checkout operations are simulated. No live integration, fleet server or
repository-wide validation ran. [Recorded results](test-results.txt) cover
14 groups against the applied patch, including a second-page marker after a
denied write. The base file contents matched their GitHub blob IDs.

## Maintainer decisions and limits

The proposed marker blocks even `FORCE=1` for this revision. A human can
decide the PR directly or clear the marker after deciding. A new head goes
through the normal eligibility checks. The marker can pause automation
when posted by any non-author commenter, so false holds are possible.
Reading all pages adds API traffic. Both scripts should be updated together.

The runner already requires a confirmed status write **before** starting
an agent review. An identity without that permission at claim time still
stops and is directed to a maintainer. This patch preserves that concurrency
guard. If neither a comment nor a status can be recorded, no durable hand-off
exists. An operator must intervene. The proposal does not change fleet
dispatch or prevent a direct human action on GitHub.
