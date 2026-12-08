"""Validate the distributable skill and its templates using the standard library."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'second-brain'
EXPECTED = {
    'agents-block.md': {'VAULT'},
    'gitignore-lines.txt': {'VAULT'},
    'obsidian/app.json': set(),
    'obsidian/appearance.json': set(),
    'obsidian/core-plugins.json': set(),
    'obsidian/graph.json': set(),
    'vault/00-Map.md': {'DATE', 'PROJECT'},
    'vault/Welcome.md': {'DATE', 'PROJECT', 'FOLDER_TABLE'},
    'vault/Vault Conventions.md': {'DATE'},
    'vault/Glossary.md': {'DATE'},
    'vault/Source Map.md': {'DATE', 'SOURCE_LINES'},
    'vault/Knowledge Map.md': {'DATE', 'MODULE_TABLE'},
    'vault/module-index.md': {'TAG', 'DATE', 'NN_NAME', 'PURPOSE'},
}


def validate():
    errors = []
    entrypoint = SKILL / 'SKILL.md'
    if not entrypoint.is_file():
        return ['SKILL.md is missing.']
    text = entrypoint.read_text(encoding='utf-8')
    header = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    if not header:
        errors.append('SKILL.md: missing or invalid frontmatter.')
    else:
        if not re.search(r'^name: second-brain$', header[1], re.M):
            errors.append('SKILL.md: name must be second-brain.')
        if not re.search(r'^description: \S.+$', header[1], re.M):
            errors.append('SKILL.md: description is missing or empty.')
    for relative, expected in EXPECTED.items():
        path = SKILL / 'assets' / relative
        if not path.is_file():
            errors.append(f'Missing template: {relative}')
            continue
        content = path.read_text(encoding='utf-8')
        placeholders = set(re.findall(r'\{\{(.*?)\}\}', content))
        if placeholders != expected:
            errors.append(f'{relative}: expected placeholders {sorted(expected)}, found {sorted(placeholders)}')
        for placeholder in placeholders:
            if '{{' + placeholder + '}}' not in text:
                errors.append(f'{relative}: placeholder {placeholder} is not documented in SKILL.md.')
        if path.suffix == '.json':
            try:
                json.loads(content)
            except json.JSONDecodeError as error:
                errors.append(f'{relative}: invalid JSON: {error}')
    reference = SKILL / 'references' / 'distill.md'
    if not reference.is_file():
        errors.append('references/distill.md is missing.')
    elif 'references/distill.md' not in text:
        errors.append('SKILL.md does not point to references/distill.md.')
    for relative, start, end in [
        ('agents-block.md', '<!-- second-brain:start -->', '<!-- second-brain:end -->'),
        ('vault/Source Map.md', '<!-- second-brain:sources:start -->', '<!-- second-brain:sources:end -->'),
    ]:
        path = SKILL / 'assets' / relative
        if path.is_file():
            content = path.read_text(encoding='utf-8')
            if content.count(start) != 1 or content.count(end) != 1 or content.find(start) > content.find(end):
                errors.append(f'{relative}: markers missing, duplicated or out of order.')
    for relative in ['README.md', 'CONTEXT.md', 'CONTRIBUTING.md', 'CONTRIBUTORS.md', 'LICENSE', '.github/pull_request_template.md']:
        if not (ROOT / relative).is_file():
            errors.append(f'Missing publication file: {relative}')
    return errors


if __name__ == '__main__':
    failures = validate()
    for failure in failures:
        print(f'ERROR: {failure}', file=sys.stderr)
    if failures:
        sys.exit(1)
    print(f'Validation passed: SKILL.md, {len(EXPECTED)} templates and publication files.')
