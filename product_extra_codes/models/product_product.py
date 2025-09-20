# -*- coding: utf-8 -*-
from odoo import fields, models

class ProductProduct(models.Model):
    _inherit = "product.product"

    # related عشان تظهر برضه على مستوى الـ Variant
    x_sku = fields.Char(
        related="product_tmpl_id.x_sku",
        store=True,
        readonly=False
    )
    x_sh_code = fields.Char(
        related="product_tmpl_id.x_sh_code",
        store=True,
        readonly=False
    )
