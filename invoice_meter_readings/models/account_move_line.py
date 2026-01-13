from odoo import models, fields, api

class AccountMoveLine(models.Model):
    # We are EXTENDING (not replacing) invoice lines
    _inherit = 'account.move.line'


    new_reading = fields.Float(
        string='New',  # Column label in UI
        help='Current meter reading'
    )


    previous_reading = fields.Float(
        string='Previous',
        compute='_compute_previous_reading',  # Python function that fills this value
        store=True,     # Save result in DB (important)
        readonly=True   # User cannot edit it
    )


    actual_reading = fields.Float(
        string='Actual',
        compute='_compute_actual_reading',
        store=True,
        readonly=True
    )


    quantity = fields.Float(
        compute='_compute_quantity_from_actual',
        store=True,
        readonly=False
    )


    @api.depends(
        'product_id',
        'move_id.partner_id',
        'move_id.invoice_date',
        'move_id.state'
    ) # Recompute when:# Product changes # Customer changes # Invoice date changes # Invoice is posted
    
    def _compute_previous_reading(self):
        for line in self:
            previous = 0.0

            if not line.product_id or not line.move_id.partner_id:
                line.previous_reading = 0.0
                continue
            domain = [
                ('move_id.partner_id', '=', line.move_id.partner_id.id),
                ('product_id', '=', line.product_id.id),
                ('move_id.state', '=', 'posted'),
                ('move_id.move_type', '=', 'out_invoice'),
                ('move_id.invoice_date', '<', line.move_id.invoice_date),
                ('id', '!=', line.id),
            ]
# This search means: # Same customer # Same product # Only POSTED invoices # Only CUSTOMER invoices
# Older than current invoice # Exclude current line

            last_line = self.search(
                domain,
                order='move_id.invoice_date desc',
                limit=1
            )

            if last_line:
                previous = last_line.new_reading or 0.0
            line.previous_reading = previous

    @api.depends('new_reading', 'previous_reading')
    def _compute_actual_reading(self):
        for line in self:
            line.actual_reading = line.new_reading - line.previous_reading

    @api.depends('actual_reading')
    def _compute_quantity_from_actual(self):
        for line in self:
            line.quantity = line.actual_reading
