{
    'name': 'Flexible Chatter',
    'version': '19.0.1.0.0',
    'summary': 'Resize the chatter panel by dragging — collapse, expand, and save your preferred width',
    'description': 'See static/description/index.html for full description.',
    'author': 'Fathima Liliya',
    'category': 'Discuss',
    'depends': ['mail', 'web'],
    'data': [],
    'images': ['static/description/banner.png'],
    'assets': {
        'web.assets_backend': [
            'flexible_chatter/static/src/css/flexible_chatter.css',
            ('append', 'flexible_chatter/static/src/js/flexible_chatter.js'),
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
    'price': 0,
    'currency': 'EUR',
}
