from odoo import fields, models
from odoo.tools import SQL


class PurchaseReportInherit(models.Model):
    _inherit = "purchase.report"

    # Campos nuevos
    analytic_account_id = fields.Many2one('account.analytic.account', string="Cuenta Analítica")
    vehicle_id = fields.Many2one('fleet.vehicle', string="Vehículo")
    phase_id = fields.Many2one('project.task.phase', string="Fase")

    # Odoo 20: el reporte se arma con _select_list/_groupby_list sobre TableSQL
    def _select_list(self, table):
        return super()._select_list(table) + [
            SQL("%s AS analytic_account_id", table.account_analytic_id),
            SQL("%s AS vehicle_id", table.vehicle_id),
            SQL("%s AS phase_id", table.phase_id),
        ]

    def _groupby_list(self, table):
        return super()._groupby_list(table) + [
            table.account_analytic_id,
            table.vehicle_id,
            table.phase_id,
        ]
