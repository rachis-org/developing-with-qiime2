"""Resolve {term} roles against the rachis glossary (news.rachis.org).

The rachis glossary is the single source of truth for glossary terms. It is built
with mystmd, whose objects.inv lists each glossary term as a `std:label` entry named
`term-<term in lowercase>`, while Sphinx's {term} role looks for `std:term`
entries, so intersphinx alone does not resolve {term} roles against it.

This extension handles Sphinx's `missing-reference` event: a {term} role that the
book's own glossary does not define is linked to the matching entry in the
intersphinx inventory named `rachis` (see `intersphinx_mapping` in _config.yml).
Terms that neither glossary defines still produce Sphinx's usual warning.
"""
from docutils import nodes

INVENTORY = 'rachis'


def resolve_term(app, env, node, contnode):
    if node.get('refdomain') != 'std' or node.get('reftype') != 'term':
        return None
    inventory = getattr(env, 'intersphinx_named_inventory', {}).get(INVENTORY, {})
    entry = inventory.get('std:label', {}).get('term-' + node['reftarget'].lower())
    if entry is None:
        return None
    project, version, uri, _ = entry
    reference = nodes.reference('', '', internal=False, refuri=uri,
                                reftitle=f'(in {project or INVENTORY})')
    reference.append(contnode)
    return reference


def setup(app):
    app.setup_extension('sphinx.ext.intersphinx')
    app.connect('missing-reference', resolve_term)
    return {'parallel_read_safe': True, 'parallel_write_safe': True}
