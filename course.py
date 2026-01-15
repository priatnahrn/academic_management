from odoo import api, fields, models, _

class Course(models.Model):
    _name = 'academic.course'
    _rec_name = 'name'

    name = fields.Char("Name", required=True, size=100)
    description = fields.Text(string="Description", required=False)
    responsible_id = fields.Many2one(
        comodel_name="res.users",
        string="Responsible"
    )
    session_ids = fields.One2many(
        comodel_name="academic.session",
        inverse_name="course_id",
        string="Sessions",
        required=False,
        ondelete="cascade"
    )

    _sql_constraints = [
        ('check_name_desc', 'CHECK(name <> description)', 'Field name and description cannot be the same.'),
        ('check_unique_name', 'UNIQUE(name)', 'The Course Name must be unique.')
    ]