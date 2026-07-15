# -*- coding: utf-8 -*-
from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    marca = fields.Char(
        string='Marca',
        help='Marca del producto (campo manual).',
    )
    procedencia = fields.Char(
        string='Procedencia',
        help='Procedencia del producto (campo manual).',
    )
