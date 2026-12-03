"""Resolve {term} roles against the rachis glossary (news.rachis.org).

The rachis glossary is the single source of truth for glossary terms. It is built
with mystmd, whose objects.inv lists each glossary term as a `std:label` entry named
`term-<term in lowercase>`, while Sphinx's {term} role looks for `std:term`
entries, so intersphinx alone does not resolve {term} roles against it.

This extension handles Sphinx's `missing-reference` event: the book has no glossary
of its own, so every {term} role is linked to the matching entry in the
intersphinx inventory named `rachis` (see `intersphinx_mapping` in _config.yml).
A term that the rachis glossary doesn't define still produces Sphinx's usual
warning.

The handler runs before intersphinx's own (priority 400, intersphinx uses the
default 500). Otherwise intersphinx resolves terms that Python's glossary also
defines (annotation, method, parameter, type) to docs.python.org.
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
    app.connect('missing-reference', resolve_term, priority=400)
    return {'parallel_read_safe': True, 'parallel_write_safe': True}
