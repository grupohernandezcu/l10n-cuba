# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, _
from odoo.addons.account.models.chart_template import template


class AccountChartTemplate(models.AbstractModel):
    _inherit = 'account.chart.template'

    @template('cu_public')
    def _get_cu_public_template_data(self):
        """
        Template de plan de cuentas para Unidades Presupuestadas de Tratamiento Especial
        (Sector público / presupuestado)
        """
        return {
            'name': _('Cuba - Unidades Presupuestadas'),
            'parent': 'cu_common',
            'code_digits': 7,
        }

    @template('cu_public', 'res.company')
    def _get_cu_public_res_company(self):
        return {
            self.env.company.id: {
                'account_fiscal_country_id': 'base.cu',
            },
        }
