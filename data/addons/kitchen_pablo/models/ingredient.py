from odoo import models, fields, api

class Ingredient (models.Model):
    _name = 'kitchen_pablo.ingredient'
    _description = 'Ingrediente para los platos'

    name = fields.Char(
        string="nombre",
        required=True
    )

    description = fields.Text(string="descripción")

    is_allergen = fields.Boolean(
        string="Es alérgeno",
        help="Marca si el ingrediente es un alérgeno"
    )

    dish_ids = fields.Many2many(
        'kitchen_pablo.dish',
        string="Platos",
        help="Platos que utilizan este ingrediente"
    )
