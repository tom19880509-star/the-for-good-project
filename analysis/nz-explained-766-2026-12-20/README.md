# Counting review rounds across two posting paths

NZ Explained · 20 December 2026 · Offline reference patch for the maintainers of [The For Good Project #766](https://github.com/thecolab-ai/the-for-good-project/issues/766)

This covers the review loop, following the [maintainer’s correction](https://github.com/thecolab-ai/the-for-good-project/issues/766#issuecomment-4921365955). [#894](https://github.com/thecolab-ai/the-for-good-project/pull/894) already addresses empty claims. The issue is reserved for the maintainer. We have left the work unclaimed and have made no change to any upstream runner, label or merge check.

## What reproduces

At [3c659a7](https://github.com/thecolab-ai/the-for-good-project/tree/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4), [review_rounds](https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/scripts/review_work.sh#L194-L197) queries GitHub each time. A [fallback to a conversation comment](https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/scripts/review_work.sh#L664-L690) can send work back without advancing that count. The [rework prompt's feedback reader](https://github.com/thecolab-ai/the-for-good-project/blob/3c659a7356c5f6bfd822dbca14dab0a81eb53bf4/scripts/fg-common.sh#L591-L599) also omits that feedback. A failed post on both routes can still request another fix.

In a synthetic test with a cap of three, two formal change requests plus one marked fallback counted as two. Each of the four reconciliation paths could route more rework. The proposed patch counts three and uses the existing pending check and human summary. It retains the default of ten, the explicit manual override and the restriction on setting the human-only label. It also passes the last three requests, including marked fallback comments, to authors as untrusted feedback.

## How to check the patch

Use a disposable checkout at the reference commit, Bash, jq and patch. Download the [raw patch](fg766.patch) before applying it. Inspect the diff before running it.

```sh
patch -p1 < /path/to/fg766.patch
bash scripts/test-review-rounds.sh
bash scripts/test-fg-common-backoff.sh
bash scripts/test-frame-work.sh
bash scripts/test-fg-common-queue.sh
bash scripts/test-fg-common-preflight.sh
```

We compared the original source files with the upstream tree's blob IDs. The same 32 targeted checks passed 4 times on the baseline and 32 times after applying the patch to clean copies. Some checks test new behaviour. The count does not represent 28 separate defects. The replay matched the proposed files byte for byte. All four existing suites listed above and the shell syntax checks passed. [Test log](TESTS.txt) includes expected failures on the baseline and two intentional jq errors from unavailable or malformed history.

The tests stub GitHub, Git and model execution. The separate public history check used the review states and presence of first-line markers visible on 20 December. [#755](https://github.com/thecolab-ai/the-for-good-project/pull/755), [#758](https://github.com/thecolab-ai/the-for-good-project/pull/758) and [#759](https://github.com/thecolab-ai/the-for-good-project/pull/759) had 6, 5 and 1 current CHANGES_REQUESTED reviews respectively. The same counts came back locally. These snapshots do not establish the original cause, lifetime round totals or token savings.

## Design and limits

- Each attempt reuses its public review claim ID in both posting paths. We count all formal CHANGES_REQUESTED reviews and add distinct marked conversation fallbacks without a corresponding formal entry. If a request reached GitHub before a client timeout, a second copy with the same ID adds no round. A separate attempt on the same revision has a new ID.
- An unavailable history defers review or reconciliation. A double posting failure does not enqueue rework. Pending or successful checks and human-only PRs are left alone by reconciliation. The four affected paths are in reap, start, frame and synthesis.
- Matching the first-line marker to the author's login excludes accidental quotes and markers from a different account. The marker is public and is not authentication. A user can imitate the format under their own login. Keep feedback untrusted. Historical unmarked comments are excluded and dismissed reviews follow GitHub's current state.
- This uses two paginated REST reads in place of a single GraphQL total. Check API cost and consistent cap settings across runners before adoption. We did not test live status writes, real CLI pagination, simultaneous runners or service dispatch. Existing queued and in-flight jobs are outside this patch.
- Prepared with AI assistance. This patch targets the named revision only. Please reconcile with any parallel work on [#198](https://github.com/thecolab-ai/the-for-good-project/issues/198) before applying both changes to the same review script.
