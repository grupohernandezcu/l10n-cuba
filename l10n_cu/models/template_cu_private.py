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
        Este es el template por defecto para Cuba
        """
        return {
            'name': _('Cuba - Actividad Empresarial'),
            'parent': 'cu_common',
            'code_digits': '0',
            'visible': True,
            'property_account_receivable_id': 'cu_1350020',
            'property_account_payable_id': 'cu_4050020',
            'property_account_expense_categ_id': 'cu_826',
            'property_account_income_categ_id': 'cu_900',
        }

    @template('cu_private', 'res.company')
    def _get_cu_private_res_company(self):
        return {
            self.env.company.id: {
                'account_fiscal_country_id': 'base.cu',
                'bank_account_code_prefix': '100',
                'cash_account_code_prefix': '101',
                'transfer_account_code_prefix': '1099',
                'account_default_pos_receivable_account_id': 'cu_1300020',
                'account_journal_suspense_account_id': 'cu_6993',
                'account_journal_payment_debit_account_id': 'cu_106',
                'account_journal_payment_credit_account_id': 'cu_107',
                'default_cash_difference_expense_account_id': 'cu_839',
                'default_cash_difference_income_account_id': 'cu_924',
                'account_journal_early_pay_discount_loss_account_id': 'cu_835',
                'account_journal_early_pay_discount_gain_account_id': 'cu_920',
            },
        }

    @template('cu_private', 'account.journal')
    def _get_cu_private_account_journal(self):
        """Journals personalizados para Cuba"""
        return {
            'cash_fondo_cambios': {
                'name': _('Fondo para cambios'),
                'type': 'cash',
                'code': 'FCAMB',
                'sequence': 10,
            },
            'cash_fondo_pagos_menores': {
                'name': _('Fondo para pagos menores'),
                'type': 'cash',
                'code': 'FPMEN',
                'sequence': 11,
            },
            'cash_extraido_nomina': {
                'name': _('Extraído para nómina'),
                'type': 'cash',
                'code': 'FNOM',
                'sequence': 12,
            },
            'cash_sellos': {
                'name': _('Sellos'),
                'type': 'cash',
                'code': 'FSELL',
                'sequence': 13,
            },
            'cash_tarjetas_prepagadas': {
                'name': _('Tarjetas prepagadas'),
                'type': 'cash',
                'code': 'FPREP',
                'sequence': 14,
            },
            'cash_otros_valores': {
                'name': _('Otros valores en caja'),
                'type': 'cash',
                'code': 'FOTROS',
                'sequence': 15,
            },
        }
