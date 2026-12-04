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
