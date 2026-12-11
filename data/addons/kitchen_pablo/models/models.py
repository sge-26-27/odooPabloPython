from odoo import models, fields, api


# class kitchen_pablo(models.Model):
#     _name = 'kitchen_pablo.kitchen_pablo'
#     _description = 'kitchen_pablo.kitchen_pablo'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

class Dish(models.Model):
    _name = 'kitchen_pablo.dish'
    _description = 'Plato de la carta'

    name = fields.Char(string="nombre")
    description = fields.Char(string="descripción")
    price = fields.Float(
        string="precio",
        required=True,
        help="Precio del plato"
    )

    preparation_time = fields.Integer(
        string="Tiempo de preparación",
        help="Tiempo de preparación del plato"

    )

    available = fields.Boolean(
        string="Disponible",
        help="Disponibilidad del plato"

    )

    category_id  = fields.Many2one(
        'kitchen_pablo.category',
        string="Categorías",
        ondelete='set null'
    )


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

    
