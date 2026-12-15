from odoo import models, fields, api
from datetime import timedelta


class Task(models.Model):
    _name = 'tasks_pablo.task'
    _description = 'Tareas de desarrollo'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    start_date = fields.Date(
        string="Fecha de inicio",
        required=True,
        help="Introduce aquí la fecha de inicio de la terea"
    )

    end_date = fields.Date(
        string="Fecha de finalización",
        help="Introduce aquí la fecha de finalización de la terea"
    )

    is_done = fields.Boolean(
        string="Finalizado",
        help="Marca si está finalizada la tarea"
    )

    priority = fields.Selection(
        string="Prioridad",
        selection = [
            ('low','Baja'),
            ('medium','Media'),
            ('high','Alta')
        ],
        help="Selecciona la prioridad"
    )

    sprint_id = fields.Many2one(
        'tasks_pablo.sprint',
        string="Sprint",
        ondelete='set null',
        help="Sprint al que pertenece esta tarea"
    )

    technology_ids = fields.Many2many(
        'tasks_pablo.technology',
        string="Tecnologías",
        help="Tecnologías que se usan en esta tarea"
    )

    # En la clase Task de models.py
    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código generado automáticamente a partir del sprint"
    )

    # ********** CAMPOS COMPUTADOS **************

    @api.depends('sprint_id.name')
    def _compute_code(self):

        print ("------------------- SELF: ",self,flush=True)

        for task in self:
            if not task._origin.id:
                task.code = False
            elif not task.sprint_id:
                task.code = "TSK_" + str(task._origin.id)
            else:
                task.code = task.sprint_id.name.upper() + "_" + str(task._origin.id)