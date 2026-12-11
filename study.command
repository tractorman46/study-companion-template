#!/bin/bash
# Double-click to start Study Companion (macOS). Close this window to stop the app.
cd "$(dirname "$0")" || exit 1
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
if ! command -v uv >/dev/null 2>&1; then
  echo "uv is not installed. See README.md, 'One-time setup: Mac'."
  read -r -p "Press Enter to close."
  exit 1
fi
uv run study "$@"
status=$?
if [ $status -ne 0 ]; then
  echo
  echo "Study Companion stopped with an error. Copy the text above into Claude Code."
  read -r -p "Press Enter to close."
fi
exit $status
