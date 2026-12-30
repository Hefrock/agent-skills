#!/usr/bin/env bash
# cron_check.sh -- unattended wrapper for check_vault_privacy.py, for an OS-level
# scheduler (systemd user timer, launchd, cron) rather than an interactive Claude
# session. check_vault_privacy.py itself needs no MCP or Claude -- it's a plain
# directory scan -- so this can run fully detached from any session.
#
# This is a detector, not a fixer: it logs and (best-effort) notifies, but never
# proposes or applies a fix -- that's /privacy-audit's step 3, which genuinely
# needs a live Claude session with the obsidian-vault MCP server connected to
# hand off to wiki-operator. Run /privacy-audit interactively once notified.
#
# Usage: cron_check.sh /path/to/vault [/path/to/log/file] [retention-days]
#
# The log line is JSON-per-line: timestamp, status, blocked, and
# check_vault_privacy.py's own --json output verbatim (null if it produced none).
# status is "clean" (everything read, nothing high-severity; lower-severity
# findings are still listed in result), "found" (a high-severity finding) or "unknown" (couldn't
# check: vault missing or empty, something unreadable, or the checker crashed).
# blocked is false only when status is "clean". check_vault_privacy.py's findings never contain the
# actual matched PII/secret text (only a label like "AWS access key: aws_access_key"
# and a file:line location) -- confirmed in scan_diff.py's Finding construction --
# so this log can't become a second copy of whatever triggered a finding.
#
# Because the log is pure disposable telemetry (no PII/secret text, ever), every
# run also prunes lines older than retention-days (default 90) via prune_log.py --
# automatically, no confirmation needed. This runs unattended on a schedule, so
# there's no human present to periodically clean up the log themselves; without
# this it would grow forever.

set -uo pipefail

VAULT_PATH="${1:?Usage: $0 /path/to/vault [/path/to/log/file] [retention-days]}"
LOG_FILE="${2:-$HOME/.wiki-privacy-audit.log}"
RETENTION_DAYS="${3:-90}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CHECK_SCRIPT="$SCRIPT_DIR/check_vault_privacy.py"
PRUNE_SCRIPT="$SCRIPT_DIR/prune_log.py"

RC=0
OUTPUT="$(python3 "$CHECK_SCRIPT" "$VAULT_PATH" --block-on high --json)" || RC=$?

TIMESTAMP="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
# check_vault_privacy.py --json pretty-prints (indent=2, multi-line) -- compact it
# so the log stays one JSON object per line, not one object spread across many.
COMPACT_OUTPUT="$(printf '%s' "$OUTPUT" | python3 -c 'import json, sys; print(json.dumps(json.load(sys.stdin)))' 2>/dev/null)" || COMPACT_OUTPUT=""
if [ -z "$COMPACT_OUTPUT" ]; then
  # No usable result. Don't trust RC here: a Python traceback also exits 1,
  # the same code as "found something".
  STATUS=unknown
  COMPACT_OUTPUT=null
else
  case "$RC" in
    0) STATUS=clean ;;
    1) STATUS=found ;;
    *) STATUS=unknown ;;
  esac
fi
BLOCKED=true
[ "$STATUS" = clean ] && BLOCKED=false
printf '{"timestamp": "%s", "status": "%s", "blocked": %s, "result": %s}\n' "$TIMESTAMP" "$STATUS" "$BLOCKED" "$COMPACT_OUTPUT" >> "$LOG_FILE"

python3 "$PRUNE_SCRIPT" --log-file "$LOG_FILE" --retention-days "$RETENTION_DAYS" >&2

if [ "$STATUS" != clean ]; then
  if [ "$STATUS" = found ]; then
    MESSAGE="wiki-privacy-audit: high-severity finding(s) in vault -- run /privacy-audit"
    case "$COMPACT_OUTPUT" in
      *'"complete": false'*) MESSAGE="$MESSAGE (some notes could not be read)" ;;
    esac
  else
    MESSAGE="wiki-privacy-audit: could not check the whole vault, so this is NOT a clean result -- run /privacy-audit"
  fi
  # Best-effort notification only -- never the finding's own text, just "go look."
  # Under a plain cron job (no DISPLAY/DBUS session), neither of these will fire;
  # the log file is the reliable signal there. Under a systemd --user timer or
  # launchd agent running in a real login session, one of these should work.
  if command -v notify-send >/dev/null 2>&1; then
    notify-send "Privacy Audit" "$MESSAGE" || true
  elif command -v osascript >/dev/null 2>&1; then
    osascript -e "display notification \"$MESSAGE\" with title \"Privacy Audit\"" || true
  else
    echo "$MESSAGE" >&2
  fi
fi

# Always exit 0: the scheduler's own success/failure semantics are "did this run,"
# not "did it find something" -- that distinction lives in the log and the
# notification, not in whether systemd/cron reports this run as failed.
exit 0
