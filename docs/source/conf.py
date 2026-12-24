# Configuration file for the Sphinx documentation builder.

# -- Permite destacar as linhas das tabelas via .CSS
from docutils import nodes
from docutils.parsers.rst import roles

def destaque_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    node = nodes.inline(text, text, classes=['linha-destaque'])
    return [node], []

def destaque_lilas_claro_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    node = nodes.inline(text, text, classes=['destaque-lilas-claro'])
    return [node], []
    
def destaque_amarelo_claro_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    node = nodes.inline(text, text, classes=['destaque-amarelo-claro'])
    return [node], []

def destaque_verde_claro_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    node = nodes.inline(text, text, classes=['destaque-verde-claro'])
    return [node], []

def linha_destaque_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    node = nodes.inline(rawtext, text, classes=['linha-destaque'])
    return [node], []

def destaque_amarelo_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    node = nodes.inline(rawtext, text, classes=['destaque-amarelo'])
    return [node], []

def destaque_azul_claro_role(name, rawtext, text, lineno, inliner, options={}, content=[]):
    node = nodes.inline(rawtext, text, classes=['destaque-azul-claro'])
    return [node], []

roles.register_local_role('destaque-lilas-claro', destaque_lilas_claro_role)
roles.register_local_role('destaque-amarelo', destaque_amarelo_role)
roles.register_local_role('destaque', destaque_role)
roles.register_local_role('destaque-azul-claro', destaque_azul_claro_role)
roles.register_local_role('destaque-amarelo-claro', destaque_amarelo_claro_role)
roles.register_local_role('linha-destaque', linha_destaque_role)
roles.register_local_role('destaque-verde-claro', destaque_verde_claro_role)

#-- Versão principal / Funcional
#-- Menu seletor de versões (flyout menu), URL e título lateral.
version = 'v. 2.7'

#-- Edição exata da build
#-- Rodapé da página, capa do PDF gerado e notas de copyright.
release = 'v. 2.7'

rst_epilog = f"""
.. |versao| replace:: {version}
"""

# -- Project information
project = 'Manual de Integração do PNCP'
copyright = '2026, Ministério da Gestão e Inovação em Serviços Públicos - MGI'
author = 'COPNCP/CGGES/DELOG/SEGES/MGI'

# -- General configuration
extensions = [
    'sphinx.ext.duration',
    'sphinx.ext.doctest',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.intersphinx',
]

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}
intersphinx_disabled_domains = ['std']

templates_path = ['_templates']

# -- Permite destacar as linhas "kbd" das tabelas via .CSS
html_static_path = ['_static']
html_css_files = ['custom.css',]

# -- Options for HTML output
html_theme = 'sphinx_rtd_theme'

# -- Options for EPUB output
epub_show_urls = 'footnote'

# -- Options for PDF output
latex_documents = [
    ('index', 'project.tex', 'Project Documentation',
     'Author', 'manual')
]

html_logo = "_static/img/logo-pncp-transparente-branco.png"

html_theme_options = {
     'logo_only': False,
     'display_version': True
}

# Arquivo para injetar javascript
# html_js_files = [
#     ("readthedocs.js", {"defer": "defer"}),
# ]
