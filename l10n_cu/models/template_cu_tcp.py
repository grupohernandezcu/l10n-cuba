# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, _
from odoo.addons.account.models.chart_template import template


class AccountChartTemplate(models.AbstractModel):
    _inherit = 'account.chart.template'

    @template('cu_tcp')
    def _get_cu_tcp_template_data(self):
        """
        Template de plan de cuentas TCP (Trabajadores por Cuenta Propia)
        Plan de cuentas para sector cooperativo y TCP
        """
        return {
            'name': _('Cuba - TCP/Cooperativo'),
            'parent': 'cu_common',
            'code_digits': 7,
        }

    @template('cu_tcp', 'res.company')
    def _get_cu_tcp_res_company(self):
        return {
            self.env.company.id: {
                'account_fiscal_country_id': 'base.cu',
            },
        }
