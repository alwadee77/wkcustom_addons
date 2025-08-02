from odoo import models, fields


class ResPartner(models.Model):
    _inherit = 'res.partner'

    x_vat_number = fields.Char("VAT Number")
    x_registration_number = fields.Char("Registration Number")
    x_license_number = fields.Char("License Number")
    x_unity_number = fields.Char("Unity Number")
    x_vat_document = fields.Binary("VAT Document")
    # x_vat_document_filename = fields.Char()
    # CNumber = fields.Integer()

    # x_vat_document_filename

    # vat_document = fields.Binary("VAT Document")
    # registration_document = fields.Binary("Registration Document")
    # license_document = fields.Binary("License Document")
    #
    # vat_document_filename = fields.Char("VAT Document Filename")
    # registration_document_filename = fields.Char("Registration Document Filename")
    # license_document_filename = fields.Char("License Document Filename")
    # cdn = fields.Char(string="SDN")
