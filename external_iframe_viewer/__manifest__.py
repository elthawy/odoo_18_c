# -*- coding: utf-8 -*-
{
    'name': "عارض الروابط الخارجية داخل Iframe",
    'version': '18.0.1.0.0',
    'summary': 'عرض روابط HTTPS داخل Iframe بصفحة خاصة',
    'description': """عرض روابط خارجية داخل Iframe في Odoo 18 مع التحقق من الرابط.""",
    "author": "mahmoud el tahawy",
    'depends': ['base', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/external_iframe_link_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'external_iframe_viewer/static/src/css/external_iframe_viewer.css',
        ],
    },
'images': ['static/description/icon.png'],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
    'odoo_version': '18.0'
}
