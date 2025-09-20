from odoo import api, fields, models, _
from odoo.exceptions import ValidationError

class ProductTemplate(models.Model):
    _inherit = "product.template"

    x_sku = fields.Char(string="SKU (كود المخزون)", index=True, copy=False)
    x_sh_code = fields.Char(string="SH/HS Code (التعريفة الجمركية)", index=True)

    @api.constrains('x_sku')
    def _check_unique_x_sku(self):
        if self.env['ir.config_parameter'].sudo().get_param('product_extra_codes.unique_sku') != 'True':
            return
        for rec in self:
            if rec.x_sku and self.search_count([('id', '!=', rec.id), ('x_sku', '=', rec.x_sku)]):
                raise ValidationError(_("SKU must be unique. '%s' is already used.") % rec.x_sku)

    @api.constrains('x_sh_code')
    def _check_unique_x_sh(self):
        if self.env['ir.config_parameter'].sudo().get_param('product_extra_codes.unique_sh_code') != 'True':
            return
        for rec in self:
            if rec.x_sh_code and self.search_count([('id', '!=', rec.id), ('x_sh_code', '=', rec.x_sh_code)]):
                raise ValidationError(_("SH/HS Code must be unique. '%s' is already used.") % rec.x_sh_code)
