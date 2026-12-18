from odoo import models, fields, api
from odoo.exceptions import ValidationError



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
        default=fields.Date.context_today,
        help="Introduce aquí la fecha de inicio del menú"
    )

    end_date = fields.Date(
        string="Fecha de finalización",
        help="Introduce aquí la fecha de finalización del menú"
    )

    is_active = fields.Boolean(
        string="Activo",
        help="Marca si está finalizada el menú"
    )

    dish_ids = fields.Many2many(
        'kitchen_pablo.dish',
        string="Platos",
        help="Platos de este menú"
    )

    total_price = fields.Float(
        string="Precio total de los platos",
        store=True,
        compute="_total_price",
        help="Precio total de los platos"
    )

    user_id = fields.Many2one(
        'res.users',
        string="Responsable",
        default=lambda self: self.env.user,
        help="Responsable del menú"

    )

    @api.depends('dish_ids.final_price')
    def _total_price(self):
        for menu in self:
            prices = menu.dish_ids.mapped('final_price')
            menu.total_price = sum(prices)


    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for menu in self:
            if menu.end_date and menu.end_date < menu.start_date:
                raise ValidationError(
                    "La fecha de fin del menú no puede ser anterior a la de inicio."
                )
    
    @api.constrains('is_active', 'dish_ids')
    def _check_active_with_dishes(self):
        for menu in self:
            if menu.is_active and not menu.dish_ids:
                raise ValidationError(
                    "El menú debe de tener platos"
                )

    