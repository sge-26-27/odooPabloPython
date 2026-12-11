from odoo import models, fields, api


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

    

class Sprint(models.Model):
    _name = 'tasks_pablo.sprint'
    _description = 'Sprints del proyecto'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    start_date = fields.Date(
        string="Fecha de inicio",
        required=True,
        help="Introduce aquí la fecha de inicio del sprint"
    )

    end_date = fields.Date(
        string="Fecha de finalización",
        help="Introduce aquí la fecha de finalización del sprint"
    )

    task_ids = fields.One2many(
        'tasks_pablo.task',
        'sprint_id',
        string="Tareas del sprint"
    )

class Technology(models.Model):
    _name = 'tasks_pablo.technology'
    _description = 'Sprints del proyecto'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")


    imagen = fields.Image(
        string = "",
        max_width=256,
        max_height=256,
        help="Logo de la tecnología"
    )

    task_ids = fields.Many2many(
        'tasks_pablo.task',
        string="Tareas",
        help="Tareas en las que se usa esta tecnología"
    )
