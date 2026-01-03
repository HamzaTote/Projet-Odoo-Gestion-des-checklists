from odoo import models, fields, api

class TpChecklist(models.Model):
    _name = "tp.checklist"
    _description = "Checklist TP"

    name = fields.Char(string="Titre de la checklist", required=True)
    responsable_id = fields.Many2one('res.users', string="Responsable", default=lambda self: self.env.user)
    active = fields.Boolean(string="Active", default=True)
    description = fields.Text(string="Description / Objectif")
    
    # Relation vers les lignes de checklist
    line_ids = fields.One2many('tp.checklist.line', 'checklist_id', string="Éléments")
    
    # Champ calculé pour la barre de progression
    progression = fields.Float(string="Progression", compute='_compute_progression', store=True)

    @api.depends('line_ids', 'line_ids.is_done')
    def _compute_progression(self):
        for record in self:
            total = len(record.line_ids)
            if total:
                done = len(record.line_ids.filtered(lambda x: x.is_done))
                record.progression = (done / total) * 100
            else:
                record.progression = 0.0

class TpChecklistLine(models.Model):
    _name = "tp.checklist.line"
    _description = "Ligne de Checklist"

    name = fields.Char(string="Tâche à faire", required=True)
    is_done = fields.Boolean(string="Fait ?")
    checklist_id = fields.Many2one('tp.checklist', string="Checklist parente")