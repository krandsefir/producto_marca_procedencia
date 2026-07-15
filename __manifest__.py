# -*- coding: utf-8 -*-
{
    'name': 'Producto Marca y Procedencia',
    'version': '17.0.1.0.0',
    'category': 'Inventory/Inventory',
    'summary': 'Agrega campos Marca y Procedencia al producto',
    'description': """
        Extiende el producto con dos campos manuales:
        - Marca
        - Procedencia
    """,
    'author': 'KRAND',
    'depends': ['product'],
    'data': [
        'views/product_template_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
