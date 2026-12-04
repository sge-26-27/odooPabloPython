# from odoo import http


# class KitchenPablo(http.Controller):
#     @http.route('/kitchen_pablo/kitchen_pablo', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/kitchen_pablo/kitchen_pablo/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('kitchen_pablo.listing', {
#             'root': '/kitchen_pablo/kitchen_pablo',
#             'objects': http.request.env['kitchen_pablo.kitchen_pablo'].search([]),
#         })

#     @http.route('/kitchen_pablo/kitchen_pablo/objects/<model("kitchen_pablo.kitchen_pablo"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('kitchen_pablo.object', {
#             'object': obj
#         })

