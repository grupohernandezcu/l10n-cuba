# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, _
from odoo.addons.account.models.chart_template import template


class AccountChartTemplate(models.AbstractModel):
    _inherit = 'account.chart.template'

    @template('cu_private')
    def _get_cu_private_template_data(self):
        """
        Template de plan de cuentas para Actividad Empresarial
        (Empresas privadas / sector empresarial)
        """
        return {
            'name': _('Cuba - Actividad Empresarial'),
            'parent': 'cu_common',
            'code_digits': 7,
        }

    @template('cu_private', 'res.company')
    def _get_cu_private_res_company(self):
        return {
            self.env.company.id: {
                'account_fiscal_country_id': 'base.cu',
            },
        }
