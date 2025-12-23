# -*- coding: utf-8 -*-
{
    'name': "Product Label Tax Included (4x7)",
    # ... other manifest keys ...
    'depends': ['product'],

    # Load the corrected views
    'data': [
        'views/product_views.xml', # Load the variant form view change
        'views/report_product_label_modifications.xml', # Load the label template change
    ],

    # ... rest of manifest ...
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}