from odoo import models, fields, api


class Category (models.Model):
    _name = 'kitchen_pablo.category'
    _description = 'Categoría de los platos'

    name = fields.Char(
        string="nombre",
        required=True
    )

    dish_ids  = fields.One2many(
        'kitchen_pablo.dish',
        'category_id',
        string="Platos de la categoría"
    )

