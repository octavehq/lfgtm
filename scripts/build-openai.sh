#!/usr/bin/env bash
# Build the ZIP submitted to OpenAI's plugin directory (ChatGPT and Codex).
# Output: build/openai/ and build/octave-openai-plugin.zip (gitignored)
#
# Starts from the Codex artifact and adds what the directory needs: the Octave
# MCP server, the listing and the review cases, all from openai/. It stays
# apart from build/codex, which CI mirrors to lfgtm-codex: people who installed
# that one added their own Octave server and must not get a second.

set -euo pipefail

SRC_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$SRC_ROOT/build/openai"
ZIP="$SRC_ROOT/build/octave-openai-plugin.zip"

command -v jq >/dev/null || { echo "jq required"; exit 1; }
command -v zip >/dev/null || { echo "zip required"; exit 1; }

bash "$SRC_ROOT/scripts/build-codex.sh"

rm -rf "$OUT" "$ZIP"
cp -R "$SRC_ROOT/build/codex" "$OUT"
rm -rf "$OUT/.agents"   # the local marketplace listing, for `codex plugin marketplace add`
cp "$SRC_ROOT/openai/mcp.json" "$OUT/.mcp.json"
cp -R "$SRC_ROOT/openai/assets" "$OUT/assets"

# The Codex manifest supplies name, version, author and skills.
jq -s '.[0] * .[1]' "$SRC_ROOT/build/codex/.codex-plugin/plugin.json" "$SRC_ROOT/openai/listing.json" \
  > "$OUT/.codex-plugin/plugin.json"

cat > "$OUT/README.md" <<'README'
# Octave

Octave's go-to-market skills and MCP server for ChatGPT and Codex. Install it
from the plugin directory and sign in with your Octave account; the server is
already set up.

Source: https://github.com/octavehq/lfgtm
README

python3 "$SRC_ROOT/scripts/validate_openai_package.py" "$OUT"
(cd "$OUT" && zip -qrX "$ZIP" . -x '*.DS_Store')
echo "✓ Built $ZIP ($(du -h "$ZIP" | cut -f1 | tr -d ' '))"
