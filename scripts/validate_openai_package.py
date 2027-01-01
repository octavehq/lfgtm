#!/usr/bin/env python3
"""Check a built OpenAI plugin package against the directory's submission rules.

Limits: https://developers.openai.com/plugins/deploy/submission
With --submit, also require what may still be missing from a draft upload.
"""
import argparse
import json
from pathlib import Path
import re
import struct
import sys

TEXT_LIMITS = {'displayName': 30, 'shortDescription': 30, 'longDescription': 4000, 'developerName': 80}
URLS = ('websiteURL', 'supportURL', 'privacyPolicyURL', 'termsOfServiceURL')


def https(value):
    return isinstance(value, str) and value.startswith('https://') and len(value) <= 1024


def png_size(path):
    head = path.read_bytes()[:24]
    return struct.unpack('>II', head[16:24]) if head[:8] == b'\x89PNG\r\n\x1a\n' else None


def validate(root, submit=False):
    root, errors = Path(root), []
    manifest = json.loads((root / '.codex-plugin/plugin.json').read_text())
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', manifest.get('name', '')) or len(manifest['name']) > 64:
        errors.append('name must be lowercase words joined by single hyphens')
    if not re.fullmatch(r'\d+\.\d+\.\d+', manifest.get('version', '')):
        errors.append('version must be MAJOR.MINOR.PATCH')
    if len(manifest.get('keywords', [])) > 25:
        errors.append('at most 25 keywords')

    listing = manifest.get('interface', {})
    for field, limit in TEXT_LIMITS.items():
        if not 1 <= len(listing.get(field, '')) <= limit:
            errors.append(f'interface.{field} must be 1 to {limit} characters')
    for field in URLS:
        if not https(listing.get(field)):
            errors.append(f'interface.{field} must be an https URL')
    prompts = listing.get('defaultPrompt', [])
    if len(prompts) > 3 or any(len(p) > 128 for p in prompts):
        errors.append('interface.defaultPrompt takes up to 3 prompts of 128 characters')
    for field in ('logo', 'composerIcon'):
        path = root / listing.get(field, 'missing')
        size = png_size(path) if path.is_file() else None
        if not size or size[0] != size[1] or not 48 <= size[0] <= 4096:
            errors.append(f'interface.{field} must be a square PNG of 48 to 4096 pixels')

    servers = json.loads((root / manifest['mcpServers']).read_text())['mcpServers']
    if len(servers) != 1:
        errors.append('exactly one MCP server')
    for name, server in servers.items():
        auth = server['extensions']['com.openai']['auth']
        if '?' in server['url'] or server.get('headers'):
            errors.append(f'{name}: the server URL must carry no workspace context, and no headers')
        for value in (server['url'], auth.get('authorizationUrl'), auth.get('tokenUrl'), auth.get('registrationUrl')):
            if not https(value):
                errors.append(f'{name}: server and OAuth endpoints must be https URLs')

    # A package with either of these cannot be submitted.
    for banned in ('.app.json', 'hooks'):
        if (root / banned).exists():
            errors.append(f'{banned} is not allowed in a submission')

    review = manifest['extensions']['com.openai']['review']
    cases = review['test_cases']
    if len(cases['positive']) != 5 or len(cases['negative']) != 3:
        errors.append('review needs exactly 5 positive and 3 negative cases')
    for case in cases['positive']:
        if not all(case.get(f) for f in ('description', 'prompt', 'tools_triggered', 'expected_behavior')):
            errors.append(f'incomplete positive case: {case.get("description")}')
    if {'test_credentials', 'reviewer_instructions'} & set(review):
        errors.append('reviewer access goes in the dashboard, never in the package')
    if submit and not https(review.get('demo_recording_url')):
        errors.append('review.demo_recording_url is required to submit')
    return errors


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--submit', action='store_true')
    args = parser.parse_args()
    found = validate(args.root, args.submit)
    for error in found:
        print('FAIL:', error)
    print(f'{"FAIL" if found else "PASS"}: OpenAI package ({len(found)} issues)')
    sys.exit(bool(found))
