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
    'use-case': 'use_cases',
    'instrument': 'instruments',
    'resource-type': 'resource_types',
}
LABELS = {
    'use_cases': {
        'practice': 'Harjoittelu', 'ensemble': 'Yhteissoitto',
        'analysis': 'Analyysi', 'development': 'Kehitys',
    },
    'instruments': {
        'recorder': 'Nokkahuilu', 'recorder_alto': 'Alttonokkahuilu',
        'recorder_bass': 'Bassonokkahuilu', 'recorder_soprano': 'Sopraanonokkahuilu',
        'recorder_tenor': 'Tenorinokkahuilu', 'concert_flute': 'Poikkihuilu',
        'bass': 'Basso (tarkentamaton)', 'electric_bass': 'Sähköbasso',
        'guitar': 'Kitara', 'electric_guitar': 'Sähkökitara', 'drums': 'Rummut',
        'electronic_instruments': 'Elektroniset soittimet', 'piano': 'Piano',
        'saxophone': 'Saksofoni', 'trombone': 'Pasuuna', 'trumpet': 'Trumpetti',
        'viola_da_gamba': 'Viola da gamba', 'voice': 'Laulu',
        'big_band': 'Big band', 'mixed_ensemble': 'Sekakokoonpano',
        'rhythm_section': 'Rytmisektio', 'instrument_independent': 'Soittimesta riippumaton',
    },
    'resource_types': {
        'lesson': 'Oppitunnit', 'exercise_collection': 'Harjoituskokoelma',
        'score_library': 'Nuottikirjasto', 'lead_sheet_collection': 'Lead sheet -kokoelma',
        'score_and_parts': 'Partituurit ja stemmat', 'backing_tracks': 'Harjoitustaustat',
        'dataset': 'Aineisto', 'software_library': 'Ohjelmistokirjasto',
        'application': 'Sovellus', 'reference': 'Tietolähde',
        'transcription_collection': 'Transkriptiokokoelma',
    },
    'topics': {
        'alignment': 'Kohdistus', 'annotation': 'Annotointi', 'chords': 'Soinnut',
        'comping': 'Komppaus', 'ensemble_practice': 'Yhtyeharjoittelu',
        'evaluation': 'Arviointimittarit', 'groove': 'Groove', 'harmony': 'Harmonia',
        'improvisation': 'Improvisaatio', 'notation': 'Nuotinnus', 'repertoire': 'Ohjelmisto',
        'rhythm': 'Rytmi', 'scales': 'Asteikot', 'sight_reading': 'Prima vista',
        'source_separation': 'Soitinerottelu', 'syncopation': 'Synkopointi',
        'technique': 'Soittotekniikka', 'transcription': 'Transkriptio',
        'voice_leading': 'Äänenkuljetus',
    },
}
RIGHTS_LABELS = {'Ehdollinen': 'Käyttöehdoin'}
COMBINED_USE_CASE_LABEL = 'Analyysi tai kehitys'
METADATA_LABELS = {
    'use_cases': 'Käyttötavat', 'instruments': 'Soittimet',
    'resource_types': 'Resurssityypit', 'topics': 'Aiheet',
}
RELATION_LABELS = {
    'has_loader': ('Lukija', 'Luettava aineisto'),
    'has_reader': ('Lukija', 'Luettava aineisto'),
    'requires': ('Ohjelmistoriippuvuus', 'Käyttää tätä kirjastoa'),
    'has_tool': ('Aineiston työkalu', 'Työkalun aineisto'),
    'uses_library': ('Käytetty kirjasto', 'Kirjastoa käyttävä resurssi'),
    'subset_of': ('Pääkokoelma', 'Osajoukko'),
    'derived_from': ('Lähdeaineisto', 'Johdannaisaineisto'),
}


def esc(value):
    return html.escape(str(value), quote=True)


def require(condition, location, message):
    if not condition:
        raise ValueError(f'{location}: {message}')


def parse_date(value, location):
    try:
        date = dt.date.fromisoformat(value)
        if date.isoformat() == value:
            return date
    except (TypeError, ValueError):
        pass
    raise ValueError(f'{location}: expected an ISO date (YYYY-MM-DD)')


def valid_url(value):
    if not isinstance(value, str):
        return False
    try:
        url = urlparse(value)
        return url.scheme in ('http', 'https') and bool(url.hostname)
    except ValueError:
        return False


def facet_values(resource, field):
    value = resource.get(field, [])
    return value if isinstance(value, list) else [value]


def validate_metadata(resource, location):
    for field, labels in LABELS.items():
        if field in resource:
            values = resource[field]
            require(isinstance(values, list) and all(isinstance(value, str) and value in labels for value in values),
                    f'{location}.{field}', 'expected a list of supported values')
            require(len(values) == len(set(values)), f'{location}.{field}', 'duplicate value')
    for field in ('access_details', 'provenance'):
        if field in resource:
            require(isinstance(resource[field], str) and resource[field].strip(), f'{location}.{field}', 'expected nonempty text')
    if 'links' in resource:
        require(isinstance(resource['links'], list), f'{location}.links', 'expected a list')
        for item in resource['links']:
            require(isinstance(item, dict) and valid_url(item.get('url'))
                    and isinstance(item.get('label'), str) and item['label'].strip(),
                    f'{location}.links', 'expected a label and an HTTP(S) URL')
    if 'verification' in resource:
        info = resource['verification']
        require(isinstance(info, dict), f'{location}.verification', 'expected an object')
        for flag in ('page_reviewed', 'sample_opened', 'runtime_tested'):
            require(info.get(flag) is None or type(info[flag]) is bool, f'{location}.verification.{flag}',
                    'expected true, false or null')
        require(info.get('method') == 'primary_source_review', f'{location}.verification.method', 'unknown method')
        require(valid_url(info.get('source_url')), f'{location}.verification.source_url', 'expected an HTTP(S) URL')
        parse_date(info.get('checked_at'), f'{location}.verification.checked_at')
        require(isinstance(info.get('limitations_fi'), str) and info['limitations_fi'].strip(),
                f'{location}.verification.limitations_fi', 'expected nonempty text')


def validate_relations(resources, ids):
    for resource in resources:
        location = f'{resource["id"]}.relations'
        relations = resource.get('relations', [])
        require(isinstance(relations, list), location, 'expected a list')
        seen = set()
        for relation in relations:
            require(isinstance(relation, dict), location, 'expected an object')
            kind, target = relation.get('type'), relation.get('target_id')
            require(isinstance(kind, str) and kind in RELATION_LABELS, location, 'unknown relation type')
            require(isinstance(target, str) and target in ids and target != resource['id'], location,
                    f'invalid target ID {target!r}')
            require(valid_url(relation.get('evidence_url')), location, 'expected an evidence URL')
            require(relation.get('verification_level') in ('documented', 'runtime_tested'), location,
                    'unknown verification level')
            parse_date(relation.get('checked_at'), f'{location}.checked_at')
            for field in ('dataset_version', 'library_version_constraint', 'loader_name', 'notes_fi'):
                if field in relation:
                    require(isinstance(relation[field], str) and relation[field].strip(), location, f'invalid {field}')
            key = (kind, target, relation.get('dataset_version'), relation.get('library_version_constraint'),
                   relation.get('loader_name'))
            require(key not in seen, location, 'duplicate relation')
            seen.add(key)


def load():
    doc = json.loads((ROOT / 'data/resources.json').read_text(encoding='utf-8'))
    require(isinstance(doc, dict), 'registry', 'expected an object')
    require(doc.get('schema_version') in ('1.0', '1.1'), 'schema_version', 'expected 1.0 or 1.1')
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
        validate_metadata(resource, location)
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
    validate_relations(entries, ids)
    return doc


def format_date(value):
    date = dt.date.fromisoformat(value)
    return f'{date.day}.{date.month}.{date.year}'


def link(url, label):
    return f'<a href="{esc(url)}" rel="noopener noreferrer" target="_blank">{esc(label)} <span aria-hidden="true">↗</span></a>'


def metadata_rows(resource):
    for field, label in METADATA_LABELS.items():
        if resource.get(field):
            yield label, ', '.join(LABELS[field][value] for value in resource[field])
    for field, label in [('access_details', 'Pääsyehdot'), ('provenance', 'Aineiston alkuperä')]:
        if resource.get(field):
            yield label, resource[field]


def resource_links(resource):
    for field, label in [('reference_url', 'Dokumentaatio / ehdot'), ('data_url', 'Raakadata')]:
        if resource.get(field):
            yield resource[field], label
    for item in resource.get('links', []):
        yield item['url'], item['label']


def verification_text(info):
    status = {True: 'kyllä', False: 'ei', None: 'tuntematon'}
    checks = [
        f'Lähdesivu luettu {status[info.get("page_reviewed")]}',
        f'näyte avattu {status[info.get("sample_opened")]}',
        f'käyttötesti tehty {status[info.get("runtime_tested")]}',
    ]
    return f'{format_date(info["checked_at"])} · {", ".join(checks)}. {info["limitations_fi"]}'


def related_resources(resources):
    names = {resource['id']: resource['name'] for resource in resources}
    related = {resource_id: [] for resource_id in names}
    for resource in resources:
        source = resource['id']
        for relation in resource.get('relations', []):
            target = relation['target_id']
            forward, reverse = RELATION_LABELS[relation['type']]
            details = [
                f'{label} {relation[field]}'
                for field, label in [
                    ('loader_name', 'lukija'), ('dataset_version', 'aineistoversio'),
                    ('library_version_constraint', 'kirjastoversio'),
                ] if field in relation
            ]
            status = 'Käyttötestattu' if relation['verification_level'] == 'runtime_tested' else 'Dokumentoitu'
            details.append(f'{status} {format_date(relation["checked_at"])}')
            note = ' · '.join(details)
            if relation.get('notes_fi'):
                note += '. ' + relation['notes_fi']
            for endpoint, label, peer in [(source, forward, target), (target, reverse, source)]:
                related[endpoint].append((label, peer, names[peer], note, relation['evidence_url']))
    return related


def card(resource, relations):
    resource_id = esc(resource['id'])
    name = esc(resource['name'])
    status = 'Tarkistettava linkki'
    if resource['verified']:
        date = resource['checked_at']
        status = f'Tarkistettu <time datetime="{esc(date)}">{format_date(date)}</time>'
    tags = ''.join(f'<span class="tag">{esc(value)}</span>' for value in resource['formats'])
    links = ' · '.join(link(url, label) for url, label in resource_links(resource))
    reference_links = f'\n      <p class="reference-links">{links}</p>' if links else ''
    rows = dict(metadata_rows(resource))
    uses = rows.pop('Käyttötavat', '')
    metadata = ''.join(f'\n        <dt>{esc(label)}</dt><dd>{esc(value)}</dd>'
                       for label, value in rows.items())
    use_case_meta = f'\n    <span><strong>Käyttötavat</strong> <span class="use-case-meta">{esc(uses)}</span></span>' if uses else ''
    rights_level = resource['rights_level']
    verification = ''
    if info := resource.get('verification'):
        source = link(info['source_url'], 'Tarkistuksen lähde')
        verification = f'\n      <p><strong>Tarkistuksen laajuus</strong> {esc(verification_text(info))} {source}</p>'
    connections = ''
    if relations:
        items = ''.join(
            f'<li>{esc(label)} · <a href="#r-{esc(peer)}" data-related="{esc(peer)}">{esc(name)}</a>'
            f'<br>{esc(note)} · {link(evidence, "Lähde")}</li>'
            for label, peer, name, note, evidence in relations
        )
        connections = f'\n      <p><strong>Yhteydet</strong></p><ul>{items}</ul>'
    return f'''<article class="resource" id="r-{resource_id}" data-resource-id="{resource_id}" tabindex="-1">
  <div class="resource-main">
    <div>
      <h3>{link(resource['url'], resource['name'])}</h3>
      <div class="tags">{tags}</div>
    </div>
    <button class="pin js-only" type="button" aria-label="Suosikki: {name}" aria-pressed="false" data-pin="{resource_id}">☆ Suosikki</button>
  </div>
  <div class="resource-meta">
    <span><strong>Saatavuus</strong> {esc(resource['access'])}</span>
    <span><strong>Käyttöoikeus</strong> {esc(RIGHTS_LABELS.get(rights_level, rights_level))}</span>
    <span class="status">{status}</span>{use_case_meta}
  </div>
  <details class="resource-details" open>
    <summary aria-label="{name}: lisätiedot">Lisätiedot</summary>
    <div class="detail-body">
      <p>{esc(resource['description'])}</p>
      <dl>
        <dt>Genret</dt><dd>{esc(', '.join(resource['genres']))}</dd>
        <dt>Sisältö</dt><dd>{esc(', '.join(resource['contents']))}</dd>
        <dt>Laajuus</dt><dd>{esc(resource['scope'])}</dd>
        <dt>Prioriteetti</dt><dd>P{resource['priority']}</dd>{metadata}
      </dl>
      <p><strong>Käyttöehdot</strong> {esc(resource['rights'])}</p>{reference_links}{verification}{connections}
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
    related = related_resources(data)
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
        links = '\n'.join(
            f'<li data-resource-link="{esc(resource["id"])}">'
            f'<a class="resource-jump" href="#r-{esc(resource["id"])}">{esc(resource["name"])}</a>'
            f'<a class="source-link" href="{esc(resource["url"])}" rel="noopener noreferrer" target="_blank"'
            f' aria-label="Avaa alkuperäinen lähde: {esc(resource["name"])}">↗</a></li>'
            for resource in group
        )
        category_links.append(f'''<li data-category="{esc(section_id)}">
  <a class="category-jump" href="#{quote(section_id)}"><span>{name}</span> <span class="nav-count">{count}</span></a>
  <details class="link-category" name="category-branches">
    <summary aria-label="{name}: lähteet"></summary>
    <ul class="resource-links">
{links}
    </ul>
  </details>
</li>''')
        cards = '\n'.join(card(resource, related[resource['id']]) for resource in group)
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
        'CONDITIONAL_RIGHTS_LABEL': esc(RIGHTS_LABELS['Ehdollinen']),
        'CATALOG': '\n'.join(sections),
        'STYLE': (source / 'styles.css').read_text(encoding='utf-8'),
        'SCRIPT': (source / 'catalog.js').read_text(encoding='utf-8'),
        'DATA': json.dumps(embedded, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c'),
    }
    for control, field in FACETS.items():
        labels = RIGHTS_LABELS if field == 'rights_level' else LABELS.get(field, {})
        values = list(groups) if control == 'category' else sorted(
            {value for resource in data for value in facet_values(resource, field)},
            key=lambda value: labels.get(value, value).casefold(),
        )
        options = ''.join(f'<option value="{esc(value)}">{esc(labels.get(value, value))}</option>' for value in values)
        replacements[f'OPTIONS_{control.upper().replace("-", "_")}'] = '<option value="">Kaikki</option>' + options
        if control == 'use-case':
            shortcuts = [('practice', labels['practice']), ('ensemble', labels['ensemble']),
                         ('analysis-development', COMBINED_USE_CASE_LABEL)]
            replacements['USE_CASE_SHORTCUTS'] = '\n'.join(
                f'<button type="button" class="button" aria-pressed="false" data-use-case="{value}">{esc(label)}</button>'
                for value, label in shortcuts
            ) if values else ''
            if 'analysis' in values or 'development' in values:
                union_option = f'<option value="analysis-development">{esc(COMBINED_USE_CASE_LABEL)}</option>'
                replacements['OPTIONS_USE_CASE'] += union_option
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
    related = related_resources(resources)
    urls = {resource['id']: resource['url'] for resource in resources}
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
            rights_level = resource['rights_level']
            rights_label = markdown_text(RIGHTS_LABELS.get(rights_level, rights_level))
            lines.extend((
                f'- **Saatavuus** {access} · {scope}',
                f'- **Käyttöehdot** {rights_label} · {rights}',
                f'- **Prioriteetti** P{resource["priority"]}',
            ))
            status = f'Tarkistettu {format_date(resource["checked_at"])}' if resource['verified'] else 'Tarkistettava linkki'
            lines.append(f'- **Tarkistustila** {status}')
            for label, value in metadata_rows(resource):
                lines.append(f'- **{label}** {markdown_text(value)}')
            for url, label in resource_links(resource):
                lines.append(f'- {markdown_link(url, label)}')
            if info := resource.get('verification'):
                source = markdown_link(info['source_url'], 'Tarkistuksen lähde')
                lines.append(f'- **Tarkistuksen laajuus** {markdown_text(verification_text(info))} {source}')
            for label, peer, name, note, evidence in related[resource['id']]:
                lines.append(f'- **{label}** {markdown_link(urls[peer], name)} · {markdown_text(note)} · {markdown_link(evidence, "Lähde")}')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='verify that index.html and resources.md match the sources')
    parser.add_argument('--markdown', type=Path, metavar='PATH', help='write the registry as Markdown')
    args = parser.parse_args()
    try:
        doc = load()
        dest = ROOT / 'index.html'
        markdown_dest = args.markdown
        if args.check:
            require(dest.exists() and dest.read_text(encoding='utf-8') == build(doc), 'index.html', 'run python3 scripts/build.py to regenerate')
            markdown = ROOT / 'resources.md'
            require(markdown.exists() and markdown.read_text(encoding='utf-8') == build_markdown(doc),
                    'resources.md', 'run python3 scripts/build.py to regenerate')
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
