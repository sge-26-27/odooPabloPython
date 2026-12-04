# from odoo import http


# class TasksPablo(http.Controller):
#     @http.route('/tasks_pablo/tasks_pablo', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tasks_pablo/tasks_pablo/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tasks_pablo.listing', {
#             'root': '/tasks_pablo/tasks_pablo',
#             'objects': http.request.env['tasks_pablo.tasks_pablo'].search([]),
#         })

#     @http.route('/tasks_pablo/tasks_pablo/objects/<model("tasks_pablo.tasks_pablo"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tasks_pablo.object', {
#             'object': obj
#         })

