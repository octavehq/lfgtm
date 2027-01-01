# Octave in OpenAI's plugin directory

ChatGPT and Codex share one directory. We submit one ZIP with the skills and the
Octave MCP server at <https://platform.openai.com/plugins>.

| File | What it holds |
| --- | --- |
| `openai/listing.json` | Name, descriptions, links, starter prompts, review cases, release notes |
| `openai/mcp.json` | The MCP server and its OAuth endpoints |
| `openai/assets/logo.png` | The icon |
| `scripts/build-openai.sh` | Builds and checks `build/octave-openai-plugin.zip` |

The server must be in the first upload: OpenAI doesn't support adding one to a
plugin that was submitted with skills only.

## Submit

1. Run `bash scripts/build-openai.sh` and upload `build/octave-openai-plugin.zip`.
2. Copy the domain verification token from the dashboard. octave-app must serve it
   as plain text at `https://mcp.octavehq.com/.well-known/openai-apps-challenge`.
3. Copy the redirect URI from the MCP server's page in the dashboard and approve it
   in Octave's MCP client settings. `/register` rejects a client without one.
4. Connect, then scan the tools.
5. Run every review case with the demo account, and record the walkthrough.
6. Add the recording as `review.demo_recording_url` in `openai/listing.json`, then
   rebuild. `python3 scripts/validate_openai_package.py build/openai --submit` must pass.
7. Upload again, enter the demo account in **Review details**, and submit.
8. After approval, someone still has to click **Publish**.

The demo account needs a login and password that work without a code or a second
step. Enter them only in the dashboard, never in this repository.

For an update, change `publication.release_notes`, build and upload again.
