from odoo import models, fields

class ResPartnerExtend(models.Model):
    _inherit = 'res.partner'

   # x_vat_document = fields.Binary("VAT Document")
    # x_vat_document_filename = fields.Char()

    # x_vat_document_filename

    # vat_document = fields.Binary("VAT Document")
    # registration_document = fields.Binary("Registration Document")
    # license_document = fields.Binary("License Document")
    #
    # vat_document_filename = fields.Char("VAT Document Filename")
    # registration_document_filename = fields.Char("Registration Document Filename")
    x_vat_document_filename = fields.Char("Document Filename")
    # cdn = fields.Char(string="SDN")