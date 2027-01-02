#!/usr/bin/env python3
"""Build the Codex package from the catalog-backed Copilot source tree."""

import argparse
import json
from pathlib import Path
import re
import sys
try:
    import tomllib
except ModuleNotFoundError:
    sys.exit('Python 3.11 or newer is required to build Dreamers Codex.')

from codex_global_instructions import global_block

ROOT = Path(__file__).resolve().parent.parent
PREAMBLE = """Read `../../dreamers/refs/codex-runtime.md` first. If the global Dreamers instructions aren't loaded, also read `../../dreamers/instructions/`.
"""


def frontmatter(text):
    if not text.startswith('---\n'):
        raise ValueError('Missing YAML frontmatter')
    header, body = text[4:].split('\n---\n', 1)
    fields = {}
    for line in header.splitlines():
        key, value = line.split(':', 1)
        value = value.strip()
        if value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("'"):
            value = value[1:-1].replace("''", "'")
        fields[key] = value
    if not re.fullmatch(r'[a-z][a-z0-9-]*', fields.get('name', '')) or not fields.get('description'):
        raise ValueError('Frontmatter needs name and description')
    return fields, body


def translate(text):
    text = text.replace('~/.copilot/dreamers/', '../../dreamers/')
    # Match command names only; paths such as ../../dreamers must retain their slash.
    text = re.sub(r'(?<![\w./-])/dreamers(?=[\s`*"<]|-|$)', 'dreamers', text)
    return '\n'.join(line.rstrip() for line in text.splitlines()).strip() + '\n'


def agent_toml(fields):
    lines = []
    for key, value in fields.items():
        if key == 'developer_instructions' and "'" * 3 not in value:
            encoded = "'" * 3 + "\n" + value + "'" * 3
        else:
            encoded = json.dumps(value, ensure_ascii=False)
        lines.append(f'{key} = {encoded}')
    return '\n'.join(lines) + '\n'


def package(root=ROOT):
    source = root / '.github'
    adapter = root / 'adapters/codex'
    files = {}
    for directory, target in [('dreamers/refs', 'dreamers/refs'), ('dreamers/templates', 'dreamers/templates'), ('instructions', 'dreamers/instructions'), ('skills', 'skills'), ('agents', 'agents')]:
        for path in sorted((source / directory).rglob('*.md')):
            rel = (Path(target) / path.relative_to(source / directory)).as_posix()
            if directory == 'skills' and not (path.parts[-2] == 'dreamers' or path.parts[-2].startswith('dreamers-')):
                continue
            text = path.read_text(encoding='utf-8-sig')
            if directory == 'skills' and path.name == 'SKILL.md':
                fields, body = frontmatter(text)
                description = translate(fields['description']).strip()
                text = f'---\nname: {fields["name"]}\ndescription: {json.dumps(description, ensure_ascii=False)}\n---\n\n{PREAMBLE}\n{translate(body)}'
            elif directory == 'agents':
                fields, body = frontmatter(text)
                rel = f'agents/{fields["name"]}.toml'
                text = agent_toml({
                    'name': fields['name'], 'description': translate(fields['description']).strip(),
                    'developer_instructions': translate(body),
                })
            else:
                text = translate(text)
            files[rel] = text
    files['dreamers/refs/codex-runtime.md'] = (adapter / 'runtime.md').read_text(encoding='utf-8')
    catalog = json.loads((source / 'catalog.json').read_text(encoding='utf-8'))
    for item in catalog['items']:
        if item.get('path'):
            item['path'] = item['path'].removeprefix('.github/').replace('.agent.md', '.toml')
            if item['path'].startswith('instructions/'):
                item['path'] = 'dreamers/' + item['path']
        if item.get('description'):
            item['description'] = translate(item['description']).strip()
    for collection in catalog.get('collections', []):
        collection['readmePath'] = 'README.md'
    for folder in catalog.get('folderTargets', []):
        folder['sourcePath'] = folder['sourcePath'].removeprefix('.github/')
        if folder['sourcePath'] == 'instructions':
            folder['sourcePath'] = 'dreamers/instructions'
            folder['destSubpath'] = 'dreamers/instructions'
    files['.github/catalog.json'] = json.dumps(catalog, indent=2, ensure_ascii=False) + '\n'
    files['.codex-plugin/plugin.json'] = (adapter / 'plugin.json').read_text(encoding='utf-8')
    files['README.md'] = '# Dreamers Codex\n\nGenerated from the shared Dreamers repository. Edit `.github/` sources and `adapters/codex/`, then rebuild; do not edit this output.\n'
    files['AGENTS.md'] = global_block(files)
    validate(files)
    return files


def validate(files):
    stale = re.compile(r'task\(|manage_todo_list|request_information|\$ARGUMENTS|mode:\s*[\"\']?sync|\.github/(?:agents|skills|dreamers)/|~/.copilot')
    for path, text in files.items():
        if path.endswith('.toml'):
            text = tomllib.loads(text)['developer_instructions']
        if path != 'dreamers/refs/codex-runtime.md' and stale.search(text):
            raise ValueError(f'Unconverted Copilot runtime token in {path}: {stale.search(text)[0]}')
    catalog = json.loads(files['.github/catalog.json'])
    for item in catalog['items']:
        if item.get('path') and item['path'] not in files:
            raise ValueError(f'Catalog target missing: {item["path"]}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True, help='Empty destination for generated package')
    args = parser.parse_args()
    files = package()
    if args.output.exists() and any(args.output.iterdir()):
        parser.error('Output directory must be empty; choose a fresh build directory')
    for relative, text in files.items():
        path = args.output / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8', newline='\n')
    print(f'Built and validated {len(files)} Codex package files in {args.output}')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError) as error:
        sys.exit(str(error))
