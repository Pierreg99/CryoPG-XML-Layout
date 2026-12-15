#!/usr/bin/env bash
# Retry only explicitly identified Maven Central HTTP 429 errors; never hide compiler errors.
set -euo pipefail
log=$(mktemp)
trap 'rm -f "$log"' EXIT
for attempt in 1 2; do
  set +e
  gradle --no-daemon --max-workers=2 -p native/android assembleDebug assembleDebugAndroidTest lintDebug 2>&1 | tee "$log"
  status=${PIPESTATUS[0]}
  set -e
  if [[ "$status" == 0 ]]; then exit 0; fi
  if [[ "$attempt" == 2 ]] || ! grep -Eq 'Received status code 429|429 Too Many Requests' "$log"; then exit "$status"; fi
  echo "Repository HTTP 429 observed; retrying once after 45 seconds."
  sleep 45
done
