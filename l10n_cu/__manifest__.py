# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

# List of contributors:
# Bernardo Yaser León Ávila <bernardo@idola.it>
# Yunior Rafael Hernández Cabrera <yunior@idola.it>
# Yusnel Rojas Garcia
# Julio Smith
# Segu
# Javier Escobar
# Grupo Hernandez S.R.L

{
    'name': 'Cuba - Contabilidad',
    'version': '18.0.1.0',
    'author': 'Idola Odoo Team, Comunidad cubana de Odoo',
    'category': 'Accounting/Localizations/Account Charts',
    'description': """
Cuban charts of accounts (Resolución 494/2016 modificada por 407/2019).
========================================================================

    * Defines the following chart of account templates:
        * Cuban general chart of accounts - Common base
        * Cuban chart of accounts for TCP (Trabajadores por Cuenta Propia) and Cooperatives
        * Cuban chart of accounts for Private Business Activity
        * Cuban chart of accounts for Budgeted Units (Public Sector)
        
    * Compatible with Odoo 18 new accounting template system
    """,
    'countries': ['cu'],
    'depends': [
        'account',
    ],
    'data': [
        # Datos de configuración de vistas y seguridad
        'views/account_views.xml',
        'views/res_company_views.xml',
        'views/expense_element_views.xml',
        'security/ir.model.access.csv',
    ],
    'demo': [],
    'license': 'LGPL-3',
    'auto_install': ['account'],
    'installable': True,
}
