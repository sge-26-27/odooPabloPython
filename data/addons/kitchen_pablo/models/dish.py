from odoo import models, fields, api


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

    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código del plato generado automáticamente"
    )

    discount  = fields.Float(
        string="Descuento (%)",
        help="Descuento que se aplicará al plato"
    )

    price_with_vat  = fields.Float(
        string="Precio con IVA (10%)",
        compute="_compute_price_with_vat",
        help="Precio con IVA del 10%"
    )

    final_price  = fields.Float(
        string="Precio final",
        store=True,
        compute="_final_price",
        help="Precio final del plato"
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

    @api.depends('category_id.name')
    def _compute_code(self):
        for dish in self:

            if not dish._origin.id:
                dish.code = False
            elif not dish.category_id:
                dish.code = "PLT_" + str(dish._origin.id)
            else:
                dish.code = dish.category_id.name[:3].upper() + "_" + str(dish._origin.id)
    
    @api.depends('price')
    def _compute_price_with_vat(self):
        for dish in self:
            dish.price_with_vat = (dish.price * 1.10)

    @api.depends('price','discount')
    def _final_price(self):
        for dish in self:

            if not dish.discount:
                dish.final_price = dish.price_with_vat
            else:
                dish.final_price = dish.price_with_vat * (1 - dish.discount / 100.0)

    
            
