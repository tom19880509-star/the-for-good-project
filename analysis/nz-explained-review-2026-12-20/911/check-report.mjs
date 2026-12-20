// NZ Explained · Codex assisted. Run against the locally patched PR #911 checkout.
import { spawnSync } from "node:child_process";
import { copyFileSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";

const root = process.argv[2] ?? ".";
const local = mkdtempSync(join(tmpdir(), "paper-round-"));
const validator = "scripts/check-feedback-consent.mjs";
const mailbox = "fixture-911@example.invalid";
const digits = "+64 " + "0".repeat(7); // Synthetic scanner shape only.
const org = "Synthetic Fixture Group";
const gate = "SYNTHETIC_CHECKLIST_ITEM";
const feedback = "Stream: #123\n### Consent tier\nprivate\n### Before you file\n- [x] Checked\n";
const withFinding = feedback + "### What the reviewer said\n";
const cases = [
  ["clean", feedback, 0, "passes"],
  ["email", withFinding + mailbox, 1, "Line 7: email address"],
  ["phone", withFinding + digits, 1, "Line 7: phone-shaped number"],
  ["both", withFinding + mailbox + "\n" + digits, 1, "Line 7: email address", "Line 8: phone-shaped number"],
  ["private field", feedback + "### Organisation\n" + mailbox, 1, "Organisation", "Line 7: email address"],
  ["missing record", feedback.replace("private", "org-named") + "### Organisation\n" + mailbox, 1, "No partner record", "Line 7: email address"],
  ["credit withheld", feedback.replace("private", "public") + "### Organisation\n" + org, 1, "public credit"],
  ["private attribution", feedback + "### Reviewer\n" + org, 1, "Reviewer"],
  ["warning", withFinding + org, 0, "Warnings", "passes"],
  ["unchecked", feedback + "- [ ] " + gate + " " + mailbox, 1, "unticked", "Line 6: email address"],
  ["empty", "", 2, "no issue body"],
];

try {
  for (const file of [validator, "scripts/redact-check.mjs", "server/clients/redact-patterns.mjs"]) {
    mkdirSync(join(local, dirname(file)), { recursive: true });
    copyFileSync(join(root, file), join(local, file));
  }
  mkdirSync(join(local, "partners"));
  writeFileSync(join(local, "partners/fixture.md"), `---\norg: "${org}"\nconsent: private\n---\n`);
  for (const [label, body, status, ...messages] of cases) {
    const { stdout, stderr, status: actual } = spawnSync(process.execPath, [validator], {
      cwd: local, env: { ISSUE_BODY: body }, encoding: "utf8", timeout: 5000,
    });
    const output = stdout + stderr;
    const report = status === 2 ? stderr : stdout;
    if (actual !== status || messages.some(m => !report.includes(m)) ||
        [mailbox, "fixture-911", "example.invalid", digits, "0000000", org, "fixture.md", gate].some(v => output.includes(v))) {
      throw new Error(`Check failed for ${label}. Output suppressed.`);
    }
    console.log(`PASS ${label} (exit ${status})`);
  }
  console.log(`${cases.length} synthetic cases passed on Node ${process.version}`);
} finally {
  rmSync(local, { recursive: true, force: true });
}
