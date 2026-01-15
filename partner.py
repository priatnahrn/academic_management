from odoo import api, fields, models, _

class Partner(models.Model):
    _inherit = 'res.partner'

    # Temporary comment to allow server start
    # is_instructor = fields.Boolean(string="Is Instructor")
