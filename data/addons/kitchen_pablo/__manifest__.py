{
    'name': "Cocina Pablo",

    'summary': "Resumen del módulo cocina de Pablo",

    'description': """
Módulo de cocina
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/20.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',
    'license': 'LGPL-3',
    'application': True,
    'sequence': '-1',
    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.access.csv',
        'views/menu.xml',
        'views/dish_views.xml',
        'views/category_views.xml',
        'views/ingredient_views.xml',
        'views/menu_views.xml',
       # 'views/templates.xml',
    ],
    
}

