from odoo import models, fields

class Seller(models.Model):
    _name = 'sellers.seller'
    _description = 'Seller Info'

    name = fields.Char(string='Name', required=True)
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    country_id = fields.Many2one('res.country', string='Country')
    city = fields.Char(string='City')
    street = fields.Char(string='Street')
    is_active = fields.Boolean(string='Active', default=True)
