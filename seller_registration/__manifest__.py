# __manifest__.py
{
    'name': "Sellers Registration",
    'category': 'Website',
    'summary': 'Custom Homepage for E-Commerce',
    'depends': ['website', 'website_sale'],
    'data': [
              # 'views/website_seller_signup.xml',
              'views/template.xml',
              'views/seller_form.xml',
            'views/homepage_button.xml',
            'views/website_menu.xml',  #Add this

    ],
    'installable': True,
    'application': False,
}
