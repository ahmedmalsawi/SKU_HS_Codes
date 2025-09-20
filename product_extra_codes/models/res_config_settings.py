from odoo import api, fields, models, _
from odoo.exceptions import UserError

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    x_unique_sku = fields.Boolean(
        string="Enforce unique SKU",
        config_parameter="product_extra_codes.unique_sku"
    )
    x_unique_sh_code = fields.Boolean(
        string="Enforce unique SH/HS Code",
        config_parameter="product_extra_codes.unique_sh_code"
    )

    def set_values(self):
        super().set_values()
        ICPSudo = self.env['ir.config_parameter'].sudo()

        if ICPSudo.get_param('product_extra_codes.unique_sku') == 'True':
            grouped = self.env['product.template'].sudo().read_group(
                domain=[('x_sku', '!=', False), ('x_sku', '!=', '')],
                fields=['__count'], groupby=['x_sku']
            )
            dups = [g for g in grouped if (g.get('__count') or 0) > 1]
            if dups:
                top = ', '.join(f"{g.get('x_sku')} (×{g.get('__count')})" for g in dups[:20])
                raise UserError(_("Cannot enable 'Enforce unique SKU' because duplicates exist.\n\nExamples: %s") % top)

        if ICPSudo.get_param('product_extra_codes.unique_sh_code') == 'True':
            grouped = self.env['product.template'].sudo().read_group(
                domain=[('x_sh_code', '!=', False), ('x_sh_code', '!=', '')],
                fields=['__count'], groupby=['x_sh_code']
            )
            dups = [g for g in grouped if (g.get('__count') or 0) > 1]
            if dups:
                top = ', '.join(f"{g.get('x_sh_code')} (×{g.get('__count')})" for g in dups[:20])
                raise UserError(_("Cannot enable 'Enforce unique SH/HS Code' because duplicates exist.\n\nExamples: %s") % top)
