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
    'vault/00-Mapa.md': {'DATA', 'PROJETO'},
    'vault/Bem-vindo.md': {'DATA', 'PROJETO', 'TABELA_PASTAS'},
    'vault/Convenções do vault.md': {'DATA'},
    'vault/Glossário.md': {'DATA'},
    'vault/Mapa das fontes.md': {'DATA', 'LINHAS_FONTES'},
    'vault/Mapa do Conhecimento.md': {'DATA', 'TABELA_MODULOS'},
    'vault/modulo-indice.md': {'TAG', 'DATA', 'NN_NOME', 'PROPOSITO'},
}


def validate():
    errors = []
    entrypoint = SKILL / 'SKILL.md'
    if not entrypoint.is_file():
        return ['SKILL.md ausente.']
    text = entrypoint.read_text(encoding='utf-8')
    header = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    if not header:
        errors.append('SKILL.md: frontmatter ausente ou inválido.')
    else:
        if not re.search(r'^name: second-brain$', header[1], re.M):
            errors.append('SKILL.md: name deve ser second-brain.')
        if not re.search(r'^description: \S.+$', header[1], re.M):
            errors.append('SKILL.md: description ausente ou vazia.')
    for relative, expected in EXPECTED.items():
        path = SKILL / 'assets' / relative
        if not path.is_file():
            errors.append(f'Template ausente: {relative}')
            continue
        content = path.read_text(encoding='utf-8')
        placeholders = set(re.findall(r'\{\{(.*?)\}\}', content))
        if placeholders != expected:
            errors.append(f'{relative}: placeholders esperados {sorted(expected)}, encontrados {sorted(placeholders)}')
        for placeholder in placeholders:
            if '{{' + placeholder + '}}' not in text:
                errors.append(f'{relative}: placeholder {placeholder} não documentado no SKILL.md.')
        if path.suffix == '.json':
            try:
                json.loads(content)
            except json.JSONDecodeError as error:
                errors.append(f'{relative}: JSON inválido: {error}')
    reference = SKILL / 'references' / 'destilar.md'
    if not reference.is_file():
        errors.append('references/destilar.md ausente.')
    elif 'references/destilar.md' not in text:
        errors.append('SKILL.md não aponta para references/destilar.md.')
    for relative, start, end in [
        ('agents-block.md', '<!-- second-brain:start -->', '<!-- second-brain:end -->'),
        ('vault/Mapa das fontes.md', '<!-- second-brain:fontes:start -->', '<!-- second-brain:fontes:end -->'),
    ]:
        path = SKILL / 'assets' / relative
        if path.is_file():
            content = path.read_text(encoding='utf-8')
            if content.count(start) != 1 or content.count(end) != 1 or content.find(start) > content.find(end):
                errors.append(f'{relative}: marcadores ausentes, duplicados ou fora de ordem.')
    for relative in ['README.md', 'CONTEXT.md', 'CONTRIBUTING.md', 'CONTRIBUTORS.md', 'LICENSE', '.github/pull_request_template.md']:
        if not (ROOT / relative).is_file():
            errors.append(f'Arquivo de publicação ausente: {relative}')
    return errors


if __name__ == '__main__':
    failures = validate()
    for failure in failures:
        print(f'ERRO: {failure}', file=sys.stderr)
    if failures:
        sys.exit(1)
    print(f'Validação concluída: SKILL.md, {len(EXPECTED)} templates e arquivos de publicação.')
