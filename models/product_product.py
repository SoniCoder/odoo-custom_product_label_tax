# -*- coding: utf-8 -*-
from odoo import models, fields, api

# Define the field ONLY on the product.product model (variants)
class ProductProduct(models.Model):
    _inherit = 'product.product'

    @api.depends('list_price', 'taxes_id', 'currency_id')
    def _compute_price_with_taxes(self):
        """Computes the price with taxes included based on LIST PRICE and customer taxes."""
        for product in self:
            company = product.company_id or self.env.company
            if product.taxes_id:
                taxes = product.taxes_id.with_context(force_company=company.id).compute_all(
                    price_unit=product.list_price, # Base price for calculation
                    currency=product.currency_id,
                    quantity=1,
                    product=product,
                    partner=False
                )
                product.price_with_taxes = taxes['total_included']
            else:
                product.price_with_taxes = product.list_price # Fallback if no taxes

    price_with_taxes = fields.Monetary(
        string="Sales Price (Tax Incl. List Price)",
        compute='_compute_price_with_taxes',
        store=True, # Reverted store back to True, seems unrelated to the FK issue
        currency_field='currency_id',
        help="Sales price including customer taxes, calculated based on the default List Price."
    )

# DO NOT include the ProductTemplate class inheritance here anymore