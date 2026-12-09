#!/usr/bin/env python3
"""Validate the resource registry and generate index.html and resources.md."""

import argparse
import datetime as dt
import html
import json
import re
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote, urlparse

ROOT = Path(__file__).resolve().parents[1]
FACETS = {
    'category': 'category',
    'format': 'formats',
    'content': 'contents',
    'access': 'access',
    'rights': 'rights_level',
}


def esc(value):
    return html.escape(str(value), quote=True)


def require(condition, location, message):
    if not condition:
        raise ValueError(f'{location}: {message}')


def parse_date(value, location):
    try:
        return dt.date.fromisoformat(value)
    except (TypeError, ValueError):
        raise ValueError(f'{location}: expected an ISO date (YYYY-MM-DD)') from None


def valid_url(value):
    if not isinstance(value, str):
        return False
    try:
        url = urlparse(value)
        return url.scheme in ('http', 'https') and bool(url.hostname)
    except ValueError:
        return False


def facet_values(resource, field):
    value = resource[field]
    return value if isinstance(value, list) else [value]


def load():
    doc = json.loads((ROOT / 'data/resources.json').read_text(encoding='utf-8'))
    require(isinstance(doc, dict), 'registry', 'expected an object')
    require(doc.get('schema_version') == '1.0', 'schema_version', 'expected 1.0')
    parse_date(doc.get('updated_at'), 'updated_at')

    entries = doc.get('resources')
    require(isinstance(entries, list) and entries, 'resources', 'expected a nonempty list')
    ids = set()
    urls = set()
    facet_labels = {field: {} for field in FACETS.values()}
    for index, resource in enumerate(entries):
        require(isinstance(resource, dict), f'resources[{index}]', 'expected an object')
        location = f'resources[{index}] ({resource.get("id", "missing ID")})'
        for field in ('id', 'name', 'url', 'category', 'access', 'rights_level', 'scope', 'description', 'rights'):
            value = resource.get(field)
            require(isinstance(value, str) and value.strip(), f'{location}.{field}', 'expected nonempty text')

        resource_id = resource['id']
        require(re.fullmatch(r'[a-z0-9][a-z0-9-]*', resource_id), f'{location}.id', 'use lowercase letters, digits and hyphens')
        require(resource_id not in ids, f'{location}.id', 'duplicate ID')
        ids.add(resource_id)

        for field in ('genres', 'formats', 'contents'):
            value = resource.get(field)
            require(
                isinstance(value, list) and all(isinstance(item, str) and item.strip() for item in value),
                f'{location}.{field}', 'expected a list of nonempty text values',
            )
        for field, labels in facet_labels.items():
            values = facet_values(resource, field)
            require(len(values) == len(set(values)), f'{location}.{field}', 'duplicate value')
            for value in values:
                require(value == value.strip(), f'{location}.{field}', f'remove surrounding whitespace from {value!r}')
                canonical = labels.setdefault(value.casefold(), value)
                require(value == canonical, f'{location}.{field}', f'use {canonical!r} in place of {value!r}')

        priority = resource.get('priority')
        require(type(priority) is int and priority in (1, 2, 3), f'{location}.priority', 'expected 1, 2 or 3')
        require(type(resource.get('verified')) is bool, f'{location}.verified', 'expected true or false')
        require(
            resource['rights_level'] in ('Avoin', 'Ehdollinen', 'Rajoitettu', 'Tarkistettava'),
            f'{location}.rights_level', 'unknown rights level',
        )
        for field in ('url', 'reference_url', 'data_url'):
            value = resource.get(field)
            if field == 'url' or value not in (None, ''):
                require(valid_url(value), f'{location}.{field}', 'expected an HTTP(S) URL')
        if resource['url'] in urls:
            print(f'Note: shared URL for {resource_id}: {resource["url"]}')
        urls.add(resource['url'])

        checked_at = resource.get('checked_at')
        if resource['verified'] or checked_at not in (None, ''):
            parse_date(checked_at, f'{location}.checked_at')

    featured = doc.get('featured_ids', [])
    require(isinstance(featured, list), 'featured_ids', 'expected a list of resource IDs')
    for index, resource_id in enumerate(featured):
        require(isinstance(resource_id, str) and resource_id in ids, f'featured_ids[{index}]', f'unknown resource ID {resource_id!r}')
    require(len(featured) == len(set(featured)), 'featured_ids', 'duplicate resource ID')
    return doc


def format_date(value):
    date = dt.date.fromisoformat(value)
    return f'{date.day}.{date.month}.{date.year}'


def link(url, label):
    return f'<a href="{esc(url)}" rel="noopener noreferrer" target="_blank">{esc(label)} <span aria-hidden="true">↗</span></a>'


def card(resource):
    resource_id = esc(resource['id'])
    name = esc(resource['name'])
    status = 'Tarkistettava linkki'
    if resource['verified']:
        date = resource['checked_at']
        status = f'Tarkistettu <time datetime="{esc(date)}">{format_date(date)}</time>'
    tags = ''.join(f'<span class="tag">{esc(value)}</span>' for value in resource['formats'])
    links = ' · '.join(
        link(resource[field], label)
        for field, label in [('reference_url', 'Dokumentaatio / ehdot'), ('data_url', 'Raakadata')]
        if resource.get(field)
    )
    reference_links = f'\n      <p class="reference-links">{links}</p>' if links else ''
    return f'''<article class="resource" id="r-{resource_id}" data-resource-id="{resource_id}">
  <div class="resource-main">
    <div>
      <h3>{link(resource['url'], resource['name'])}</h3>
      <div class="tags">{tags}</div>
    </div>
    <button class="pin js-only" type="button" aria-label="Suosikki: {name}" aria-pressed="false" data-pin="{resource_id}">☆ Suosikki</button>
  </div>
  <div class="resource-meta">
    <span><strong>Saatavuus</strong> {esc(resource['access'])}</span>
    <span><strong>Käyttöoikeus</strong> {esc(resource['rights_level'])}</span>
    <span class="status">{status}</span>
  </div>
  <details class="resource-details" open>
    <summary aria-label="{name}: lisätiedot">Lisätiedot</summary>
    <div class="detail-body">
      <p>{esc(resource['description'])}</p>
      <dl>
        <dt>Genret</dt><dd>{esc(', '.join(resource['genres']))}</dd>
        <dt>Sisältö</dt><dd>{esc(', '.join(resource['contents']))}</dd>
        <dt>Laajuus</dt><dd>{esc(resource['scope'])}</dd>
        <dt>Prioriteetti</dt><dd>P{resource['priority']}</dd>
      </dl>
      <p><strong>Käyttöehdot</strong> {esc(resource['rights'])}</p>{reference_links}
    </div>
  </details>
</article>'''


def group_resources(resources):
    groups = {}
    for resource in resources:
        groups.setdefault(resource['category'], []).append(resource)
    return groups


def grouped_registry(doc, groups):
    return {**doc, 'resources': [resource for group in groups.values() for resource in group]}


def registry_changed(doc, index):
    if not index.exists():
        return False
    match = re.search(
        r'<script id="catalog-data" type="application/json">([^<]+)</script>',
        index.read_text(encoding='utf-8'),
    )
    if match is None:
        return False
    try:
        previous = json.loads(match[1])
    except json.JSONDecodeError:
        return False

    current = grouped_registry(doc, group_resources(doc['resources']))
    if isinstance(previous, list):
        return previous != current['resources']
    if not isinstance(previous, dict) or previous.pop('updated_at', None) != current.pop('updated_at'):
        # A manually supplied date takes precedence.
        return False
    return previous != current


def save_registry(doc):
    path = ROOT / 'data/resources.json'
    file = NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False)
    temporary = Path(file.name)
    try:
        with file:
            json.dump(doc, file, ensure_ascii=False, indent=2)
            file.write('\n')
        temporary.chmod(path.stat().st_mode)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def build(doc):
    groups = group_resources(doc['resources'])
    embedded = grouped_registry(doc, groups)
    data = embedded['resources']
    resources_by_id = {resource['id']: resource for resource in data}
    sections = []
    category_links = []
    section_ids = set()
    for category, group in groups.items():
        slug = re.sub(r'[^\w]+', '-', category.casefold()).strip('-') or 'muu'
        section_id = f'aihealue-{slug}'
        if section_id in section_ids:
            section_id = f'{section_id}--{len(sections) + 1}'
        section_ids.add(section_id)
        name = esc(category)
        count = len(group)
        category_links.append(
            f'<li><a href="#{quote(section_id)}">{name}<span class="nav-count">{count}</span></a></li>'
        )
        cards = '\n'.join(card(resource) for resource in group)
        sections.append(f'''<section class="resource-section">
  <div class="section-heading"><h2 id="{esc(section_id)}" tabindex="-1">{name}</h2><span class="count">{count} lähdettä</span></div>
  <div class="cards">
{cards}
  </div>
</section>''')

    featured = [resources_by_id[resource_id] for resource_id in doc.get('featured_ids', [])]
    featured_section = ''
    if featured:
        links = ' · '.join(link(resource['url'], resource['name']) for resource in featured)
        featured_section = f'<details class="info"><summary>Poimintoja hakemistosta</summary><p>{links}</p></details>'

    source = ROOT / 'src'
    replacements = {
        'RESOURCE_COUNT': str(len(data)),
        'CATEGORY_COUNT': str(len(groups)),
        'VERIFIED_COUNT': str(sum(resource['verified'] for resource in data)),
        'DATE_FI': format_date(doc['updated_at']),
        'FEATURED': featured_section,
        'CATEGORY_LINKS': '\n'.join(category_links),
        'CATALOG': '\n'.join(sections),
        'STYLE': (source / 'styles.css').read_text(encoding='utf-8'),
        'SCRIPT': (source / 'catalog.js').read_text(encoding='utf-8'),
        'DATA': json.dumps(embedded, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c'),
    }
    for control, field in FACETS.items():
        values = list(groups) if control == 'category' else sorted(
            {value for resource in data for value in facet_values(resource, field)}, key=str.casefold,
        )
        options = ''.join(f'<option value="{esc(value)}">{esc(value)}</option>' for value in values)
        replacements[f'OPTIONS_{control.upper()}'] = '<option value="">Kaikki</option>' + options
        if control == 'content':
            replacements['CONTENT_SHORTCUTS'] = '\n'.join(
                f'<button type="button" class="button" aria-pressed="false" data-content-value="{label}">{label}</button>'
                for label in ('Melodia', 'Soinnut', 'Partituuri') if label in values
            )
    template = (source / 'index.template.html').read_text(encoding='utf-8')
    return re.sub(r'@@([A-Z_]+)@@', lambda match: replacements[match[1]], template)


def markdown_text(value):
    text = html.escape(' '.join(value.split()), quote=False)
    text = re.sub(r'([\\*_\[\]\x60#~])', r'\\\1', text)
    return re.sub(r'^([-+]|[0-9]+[.)])(?= )', lambda match: match[0][:-1] + '\\' + match[0][-1], text)


def markdown_link(url, label):
    destination = quote(url, safe=":/?#[]@!$&'()*+,;=%")
    return f'[{markdown_text(label)}](<{destination}>)'


def build_markdown(doc):
    resources = doc['resources']
    groups = group_resources(resources)
    lines = [
        '# Nuottinokkaeläin – resurssihakemisto',
        '',
        f'Päivitetty {format_date(doc["updated_at"])} · {len(resources)} lähdettä · {len(groups)} aihealuetta',
    ]
    for category, group in groups.items():
        lines.extend(('', f'## {markdown_text(category)}'))
        for resource in group:
            title = markdown_link(resource['url'], resource['name'])
            description = markdown_text(resource['description'])
            lines.extend(('', f'### {title}', '', description, ''))
            for label, field in [('Genret', 'genres'), ('Formaatit', 'formats'), ('Sisältö', 'contents')]:
                values = resource[field]
                if values:
                    lines.append(f'- **{label}** {markdown_text(", ".join(values))}')
            access = markdown_text(resource['access'])
            scope = markdown_text(resource['scope'])
            rights = markdown_text(resource['rights'])
            lines.extend((
                f'- **Saatavuus** {access} · {scope}',
                f'- **Käyttöehdot** {resource["rights_level"]} · {rights}',
                f'- **Prioriteetti** P{resource["priority"]}',
            ))
            status = f'Tarkistettu {format_date(resource["checked_at"])}' if resource['verified'] else 'Tarkistettava linkki'
            lines.append(f'- **Tarkistustila** {status}')
            for label, field in [('Dokumentaatio / ehdot', 'reference_url'), ('Raakadata', 'data_url')]:
                if resource.get(field):
                    lines.append(f'- {markdown_link(resource[field], label)}')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='verify that index.html matches the sources')
    parser.add_argument('--markdown', type=Path, metavar='PATH', help='write the registry as Markdown')
    args = parser.parse_args()
    try:
        doc = load()
        dest = ROOT / 'index.html'
        markdown_dest = args.markdown
        if args.check:
            require(dest.exists() and dest.read_text(encoding='utf-8') == build(doc), 'index.html', 'run python3 scripts/build.py to regenerate')
        elif args.markdown is None:
            today = dt.date.today().isoformat()
            update_date = doc['updated_at'] != today and registry_changed(doc, dest)
            if update_date:
                doc['updated_at'] = today
            output = build(doc)
            if update_date:
                save_registry(doc)
            dest.write_text(output, encoding='utf-8')
            markdown_dest = ROOT / 'resources.md'
        if markdown_dest is not None:
            markdown_dest.write_text(build_markdown(doc), encoding='utf-8')
    except (ValueError, OSError) as exc:
        parser.exit(1, f'Error: {exc}\n')
    print(f'OK: {len(doc["resources"])} resources, {len({r["category"] for r in doc["resources"]})} categories')


if __name__ == '__main__':
    main()
