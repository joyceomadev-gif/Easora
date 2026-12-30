# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'EasorarBot',
    'version': '1.2',
    'category': 'Productivity/Discuss',
    'summary': 'Add EasorarBot in discussions',
    'website': 'https://jetsoft.com',
    'depends': ['mail'],
    'auto_install': True,
    'installable': True,
    'data': [
        'views/res_users_views.xml',
        'data/mailbot_data.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'mail_bot/static/src/scss/odoobot_style.scss',
        ],
    },
    'author': 'Easorar S.A.',
    'license': 'LGPL-3',
}
