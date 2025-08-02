from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'

    vat_number = fields.Char(string="VAT Number")
    tax_number = fields.Char(string="Tax Number")
    regist_number = fields.Char(string="Registration Number")

    vat_document = fields.Binary(string="VAT Document")
    vat_document_filename = fields.Char(string="VAT Document Filename")

    tax_document = fields.Binary(string="VAT Document")
    tax_document_filename = fields.Char(string="VAT Document Filename")

    reg_document = fields.Binary(string="VAT Document")
    reg_document_filename = fields.Char(string="VAT Document Filename")

