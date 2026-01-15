import time
from odoo import api, fields, models, _


SESSION_STATES = [('draft', 'Draft'), ('confirmed', 'Confirmed'), ('done', 'Done')]

class Session(models.Model):
    _name = 'academic.session'
    _rec_name = 'name'

    name = fields.Char("Name", required=True)
    course_id = fields.Many2one(comodel_name="academic.course", string="Course", required=True)
    instructor_id = fields.Many2one(comodel_name="res.partner", string="Instructor", required=True)
    start_date = fields.Date(string="Start Date", required=False, default=lambda self: time.strftime("%Y-%m-%d"))
    duration = fields.Integer(string="Duration", required=False)
    seats = fields.Integer(string="Seats", required=False)
    active = fields.Boolean(string="Active", default=True)
    attendee_ids = fields.One2many(
        comodel_name="academic.attendee",
        inverse_name="session_id",
        string="Attendees",
        required=False
    )
    taken_seats = fields.Float(compute="_calc_taken_seats", string="Taken Seat", required=False)

    @api.depends('attendee_ids', 'seats')
    def _calc_taken_seats(self):
        for rec in self:
            if rec.seats > 0:
                rec.taken_seats = 100.0 * len(rec.attendee_ids) / rec.seats
            else:
                rec.taken_seats = 0.0

    @api.onchange('seats', 'attendee_ids')
    def _onchange_seats(self):
        if self.seats > 0:
            self.taken_seats = 100.0 * len(self.attendee_ids) / self.seats
        else:
            self.taken_seats = 0.0

    @api.constrains('instructor_id', 'attendee_ids')
    def _check_instructor(self):
        for session in self:
            if session.instructor_id and session.attendee_ids:
                # Loop through attendees to check their partner_id
                attendee_partners = [att.partner_id.id for att in session.attendee_ids]
                if session.instructor_id.id in attendee_partners:
                    raise models.ValidationError("Instructor cannot be an Attendee in the same session!")

    def copy(self, default=None):
        self.ensure_one()
        default = dict(default or {}, name=_('Copy of %s') % self.name)
        return super(Session, self).copy(default=default)



    image_small = fields.Binary(string="Image Small")
    state = fields.Selection(string="State", selection=SESSION_STATES, required=True, readonly=True, default=SESSION_STATES[0][0])

    def action_draft(self):
        self.state = SESSION_STATES[0][0]

    def action_confirm(self):
        self.state = SESSION_STATES[1][0]

    def action_done(self):
        self.state = SESSION_STATES[2][0]
