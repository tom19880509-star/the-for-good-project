#!/usr/bin/env bash
# Usage: bash /path/to/test-needs-human.sh /path/to/patched/source
# Only the three copied scripts and the sandbox below are used.
set -euo pipefail
root="${1:-.}"
sandbox="$(mktemp -d)"
trap 'rm -rf "$sandbox"' EXIT
mkdir -p "$sandbox"/{scripts,bin,fixture}
for command in awk bash cat dirname grep head jq mktemp rm tail tee; do
  ln -s "$(command -v "$command")" "$sandbox/bin/$command"
done
for f in review_work merge_ready fg-common; do
  bash -n "$root/scripts/$f.sh"
  sed '/^main "\$@"$/d' "$root/scripts/$f.sh" > "$sandbox/scripts/$f.sh"
done
cat > "$sandbox/scripts/fixture.sh" <<'FIXTURE'
set -euo pipefail
source scripts/merge_ready.sh
source scripts/review_work.sh
ME=reviewer REPO_DIR="$PWD" AUTO_MERGE=1 MERGE=1
A=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
B=bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb
fail() { echo "FAIL $*" >&2; cat activity run.log >&2; exit 1; }
pass() { echo "ok - $*"; }
has() { grep -Fq -- "$1" activity || fail "missing $1"; }
absent() { if grep -Eq -- "$1" activity; then fail "unexpected $1"; fi; }
fresh() {
  : >activity; : >run.log
  SHA=$A CHECK=none ROUNDS=0 KIND=standard LABELS='' AUTHOR=owner
  BODY='VERDICT: NEEDS_HUMAN' RESPONSE='' STATUS_OK=1 COMMENT_OK=1 READ_OK=1
  FORCE=0 FETCHED='' DID_REVIEW=0 VERDICT_POSTED=0
  printf '[]\n' >pages
}
# Intercept the GitHub transport. The real comment-matching jq runs on pages.
gh() {
  echo "$*" >>activity
  case "$*" in
    'api repos/'*'/pulls/7 '*)
      jq -nc --arg sha "$SHA" --arg a "$AUTHOR" --arg l "$LABELS" \
        '{sha:$sha,author:$a,url:"fixture",state:"open",title:"test",merged:false,labels:$l}' ;;
    'api --paginate repos/'*'/issues/7/comments?per_page=100')
      cat pages; [ "$READ_OK" = 1 ] ;;
    'api -X POST '*)
      [ "$STATUS_OK" = 1 ] ;;
    'api graphql '*) printf 'trusted\tAPPROVED\n' ;;
    'api repos/'*'/pulls/7/reviews '*) : ;;
    'pr comment '*)
      [ "$COMMENT_OK" = 1 ] || return 1
      if [[ "$*" == *'--body-file -' ]]; then
        cat >posted
        jq -Rsc '[{user:{login:"reviewer"},body:.}]' posted >>pages
      fi ;;
    'pr view '*'.author.login') echo "$AUTHOR" ;;
    'pr view '*'.headRefOid') echo "$SHA" ;;
    'pr view '*|'pr review '*|'issue comment '*) : ;;
    'pr edit 7 '*|api\ repos/*/commits/*/statuses\ *) : ;;
    *) echo "UNEXPECTED $*" >>activity; return 1 ;;
  esac
}
git() { if [[ "$*" == *'rev-parse HEAD' ]]; then echo "${FETCHED:-$SHA}"; fi; }
make_worktree() { WORKTREE="$PWD/fixture"; }
remove_worktree() { :; }
# Check the real claim guard once. Later tests begin after a mocked claim.
sleep() { :; }
fresh; STATUS_OK=0
if claim_pr 7 >run.log 2>&1; then fail 'unconfirmed initial claim accepted'; fi
has 'state=pending'; absent 'UNEXPECTED|AGENT|pr review|pr comment'
grep -q 'ask a maintainer' run.log || fail 'no escalation advice'
pass 'initial status denied leaves claim unconfirmed and advises escalation'
claim_pr() { echo CLAIM >>activity; }
release_pr() { echo RELEASE >>activity; }
check_state() { echo "$CHECK"; }
review_rounds() { echo "$ROUNDS"; }
pr_review_kind() { echo "$KIND"; }
issue_addressed_by_pr() { echo 10; }
pr_is_framing() { return 1; }
pr_is_synthesis() { return 1; }
set_status_label() { echo "LABEL $*" >>activity; }
required_for_pr() { echo 1; }
is_trusted() { return 0; }
run_agent() {
  echo AGENT >>activity
  printf '%s\n' "$1" >prompt
  [ -z "$BODY" ] || printf '%s\n' "$BODY" > "$REVIEW_FILE"
  printf '%s\n' "$RESPONSE"
}
run() {
  : >activity; DID_REVIEW=0; VERDICT_POSTED=0; rc=0
  review_one 7 >run.log 2>&1 || rc=$?
  absent 'UNEXPECTED|pr merge|--add-label|--remove-label'
}
quiet() {
  absent 'CLAIM|AGENT|pr comment|pr review|issue comment|LABEL|api -X'
  [ "$DID_REVIEW:$VERDICT_POSTED" = 0:0 ] || fail 'skip counted'
}
human() {
  [ "$rc:$VERDICT_POSTED" = 0:1 ] || fail 'handoff not recorded'
  has 'pr comment'; has 'state=pending'; has 'description=Awaiting human maintainer'
  absent 'pr review|issue comment|LABEL|state=success|state=failure'
  grep -Fqx "<!-- fg-needs-human:$SHA -->" posted || fail 'missing marker'
  grep -Fq 'VERDICT: NEEDS_HUMAN' prompt || fail 'missing prompt instruction'
  grep -Fq -- "$BODY" posted || fail 'missing review'
}
fresh; run; human; CHECK=pending; run; quiet
pass 'standard prompt and durable hand-off below round cap'
fresh; KIND=method; STATUS_OK=0; BODY='Requires a maintainer'; RESPONSE='VERDICT: NEEDS_HUMAN'
run; human; grep -q "Couldn't set" run.log || fail 'missing status warning'
run; quiet; FORCE=1; run; quiet
pass 'method prompt, transcript verdict, denied final status, marker on page two, FORCE'
evaluate_pr 7 >run.log 2>&1 || fail 'merge gate'
has '.headRefOid'; absent 'api graphql|api -X|pr merge'
pass 'merge_ready stops before counting existing approvals'
SHA=$B; FORCE=0; run; human
pass 'new head is eligible'
fresh; READ_OK=0; run; quiet; evaluate_pr 7 >run.log 2>&1 || fail 'gate read'
absent 'api graphql|api -X|pr merge'
pass 'failed pagination defers both scripts'
fresh; COMMENT_OK=0; run
[ "$rc:$VERDICT_POSTED" = 1:0 ] || fail 'failed comment counted'
has RELEASE; absent 'pr review|issue comment|LABEL|api -X'
pass 'failed hand-off reports failure and releases claim'
fresh; CHECK=pending
jq -nc --arg m "<!-- fg-needs-human:$A -->" \
 '[{user:{login:"owner"},body:$m},{user:{login:"other"},body:("quoted\n"+$m)}]' >pages
run; human
pass 'claim pending alone, PR author marker and quoted marker do not park'
fresh; CHECK=pending; ROUNDS=10; run; quiet
fresh; CHECK=success; run; quiet
fresh; CHECK=failure; run; quiet
fresh; LABELS='review: human-only'; FORCE=1; run; quiet
fresh; AUTHOR=reviewer; run; quiet
pass 'round cap, prior success/failure, human-only and self-review guards'
fresh; FETCHED=$B; run; has RELEASE; absent 'AGENT|pr (review|comment)|api -X'
pass 'changed checkout before review'
fresh; BODY=''; RESPONSE='VERDICT: PASS'; run
has 'pr comment'; absent 'pr review|api -X|LABEL'
[ "$VERDICT_POSTED" = 0 ] || fail 'missing file counted as review'
pass 'no review body retains diagnostic retry'
for bad in 'VERDICT: NEEDS_WORK' 'VERDICT: PASSING' 'VERDICT: UNKNOWN' 'quoted VERDICT: PASS' 'no verdict'; do
  fresh; BODY="$bad"; run
  has '--request-changes'; has 'state=failure'; has 'LABEL 10 changes-requested'
  absent 'state=success|--approve'
done
pass 'NEEDS_WORK and malformed, unknown, quoted, absent verdicts route to rework'
fresh; BODY='VERDICT: PASS'; RESPONSE='VERDICT: NEEDS_HUMAN'; run
has '--request-changes'; absent 'state=success|--approve'
fresh; BODY=$'VERDICT: NEEDS_HUMAN\nVERDICT: PASS'; run
has '--request-changes'; absent 'state=success|--approve'
pass 'conflicting explicit verdicts cannot approve'
fresh; AUTO_MERGE=0; BODY='VERDICT: PASS'; run
has '--approve'; has 'state=success'; absent 'LABEL|state=failure|--request-changes'
pass 'valid PASS retains existing review route (mock only)'
FIXTURE
cd "$sandbox"
env -i PATH="$PWD/bin" HOME="$PWD" TMPDIR="$PWD" "$PWD/bin/bash" scripts/fixture.sh
