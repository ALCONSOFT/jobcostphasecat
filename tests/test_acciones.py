import ast

from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestAccionSolicitudesDeCompra(TransactionCase):

    def test_menu_solicitudes_de_compra_se_puede_abrir(self):
        """El dominio del menú "Solicitudes de Compra" debe poder buscarse.

        Odoo 18 ignoraba en silencio un filtro sobre un campo calculado no
        almacenado; Odoo 20 lanza error y el menú no abría.
        """
        action = self.env.ref('jobcostphasecat.action_purchase_request_tree_main')
        domain = ast.literal_eval(action.domain or '[]')
        todas = self.env['purchase.request'].search_count([])
        self.assertEqual(self.env['purchase.request'].search_count(domain), todas)
