from odoo import models,fields

class task(models.Model):
    _name = 'todo.task'
    _description = 'To Do Tasks'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name= fields.Char(required=1, default="New Task")
    assigned_to= fields.Many2one('res.users')
    description = fields.Text()
    due_date = fields.Date()
    state = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('complete', 'Complete'),
    ], default='new', string='Status')
    

    def action_new(self):
        for rec in self:
            rec.state='new'

    def action_in_progress(self):
        for rec in self:
            rec.state='in_progress'

    def action_complete(self):
        for rec in self:
            rec.state='complete'
