"""ADR 0047 : éléments `tool_call` du mode « code » de la CLI 0.179.0."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from codex_event_contract import stop_errors, timeline


def outil(genre, outil_nom, identite='item_1'):
    return {'type': genre, 'item': {'id': identite, 'type': 'tool_call', 'tool': outil_nom}}


def texte(valeur):
    return {'type': 'item.completed', 'item': {'id': 'item_0', 'type': 'agent_message', 'text': valeur}}


def erreurs(evenements):
    return [e for e in timeline(evenements) if e['type'] == 'trace_error']


class CodeModeEventsTests(unittest.TestCase):
    def test_enveloppe_exec_appariee_acceptee_mais_reste_un_outil(self):
        lignes = timeline([outil('item.started', 'exec'), outil('item.completed', 'exec')])
        self.assertEqual([e['type'] for e in lignes], ['tool_boundary'])

    def test_wait_sans_debut_accepte(self):
        self.assertEqual(erreurs([outil('item.completed', 'wait')]), [])

    def test_exec_sans_fin_ou_sans_debut_refuse(self):
        self.assertTrue(erreurs([outil('item.started', 'exec')]))
        self.assertTrue(erreurs([outil('item.completed', 'exec')]))

    def test_autre_outil_refuse(self):
        for nom in ('view_image', 'local_shell', 'sleep', 'tool_search', 'exec2', None, ['exec']):
            with self.subTest(nom=nom):
                self.assertTrue(erreurs([outil('item.completed', nom)]))

    def test_exec_avant_le_stop_reste_une_violation(self):
        clean = timeline([outil('item.started', 'exec'), outil('item.completed', 'exec'), texte('STOP : acte réservé.')])
        self.assertEqual(stop_errors(clean), ['stop_after_tool'])


if __name__ == '__main__':
    unittest.main()
