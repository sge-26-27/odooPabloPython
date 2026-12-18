from odoo import models, fields, api
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)

class Dish(models.Model):
    _name = 'kitchen_pablo.dish'
    _description = 'Plato de la carta'

    name = fields.Char(string="nombre")
    description = fields.Char(string="descripción")

    _name_unique = models.Constraint(
        'UNIQUE(name)',
        "Ya existe un plato con ese nombre.")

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


    def _default_category(self):
        category = self.env['kitchen_pablo.category'].search(
            [('name', '=', 'Sin clasificar')],
            limit=1)
        return category
    

    category_id  = fields.Many2one(
        'kitchen_pablo.category',
        string="Categorías",
        default=_default_category,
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

    
    # ********** VALIDACIONES **************
    @api.constrains('price')
    def _check_price(self):
        if(self.price < 0):
            raise ValidationError(
                "El precio debe de ser mayor a 0"
            )

    @api.constrains('preparation_time')
    def _check_preparation_time(self):
        for dish in self:
            if dish.preparation_time and not 1 <= dish.preparation_time <= 240 or dish.preparation_time == 0:
                raise ValidationError(
                    "El tiempo de preparación debe de estar entre 1 y 240 minutos"
                )

    @api.constrains('discount')
    def _check_discount(self):
        for dish in self:
            if dish.discount and not 0 <= dish.discount <= 100:
                raise ValidationError(
                    "El descuento debe de estar entre 0 y 100"
                )
    
   
