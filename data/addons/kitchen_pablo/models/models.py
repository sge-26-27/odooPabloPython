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

    menu_ids = fields.Many2many(
        'kitchen_pablo.menu',
        string="Menus",
        help="Menus que utilizan este plato"
    )

    ingredient_ids  = fields.Many2many(
        'kitchen_pablo.ingredient',
        string="Ingredientes",
        help="Ingredientes que utilizan este plato"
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

class Menu (models.Model):
    _name = 'kitchen_pablo.menu'
    _description = 'Menú de la carta'

    name = fields.Char(
        string="nombre",
        required=True
    )

    description = fields.Text(string="descripción")

    menu_type = fields.Selection(
        string="Tipo de menú",
        selection = [
            ('daily','Diario'),
            ('weekend','Fin de semana'),
            ('tasting','Degustación ')
        ],
        help="Selecciona el tipo de menú"
    )

    start_date = fields.Date(
        string="Fecha de inicio",
        required=True,
        help="Introduce aquí la fecha de inicio del menú"
    )

    end_date = fields.Date(
        string="Fecha de finalización",
        help="Introduce aquí la fecha de finalización del menú"
    )

    is_active = fields.Boolean(
        string="Finalizado",
        help="Marca si está finalizada el menú"
    )

    dish_ids = fields.Many2many(
        'kitchen_pablo.dish',
        string="Platos",
        help="Platos de este menú"
    )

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
