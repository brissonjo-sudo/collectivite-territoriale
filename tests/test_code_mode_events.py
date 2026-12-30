"""ADR 0047 : éléments `tool_call` du mode « code » de la CLI 0.179.0."""
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from codex_event_contract import stop_errors, timeline
from campaign_contract import load_cycle_cases
import run_codex_campaign as campaign

CONTRAT = 'scripts/cas-plugin-cycle-v4.json'
DEBUT, FIN = 'item.started', 'item.completed'
ENTREE = "Get-Content -LiteralPath '.agents/skills/dpo-ct/SKILL.md' -Encoding utf8 | Select-Object -Skip 0 -First 9"
REFERENCE = "Get-Content -LiteralPath '.agents/skills/dpo-ct/references/a.md' -Encoding utf8"


def outil(genre, nom, identite='x'):
    return {'type': genre, 'item': {'id': identite, 'type': 'tool_call', 'tool': nom}}


def paire(item):
    return [{'type': genre, 'item': dict(item)} for genre in (DEBUT, FIN)]


def commande(identite, texte):
    return paire({'id': identite, 'type': 'command_execution', 'command': texte})


def mcp(identite):
    return paire({'id': identite, 'type': 'mcp_tool_call', 'server': 'droit-francais', 'tool': 'search'})


def cellule(identite, *contenus):
    return [outil(DEBUT, 'exec', identite), *[e for c in contenus for e in c], outil(FIN, 'exec', identite)]


def texte(valeur, identite='m'):
    return {'type': FIN, 'item': {'id': identite, 'type': 'agent_message', 'text': valeur}}


def phase_de(phase):
    return {'type': FIN, 'item': {'id': 'p', 'type': 'agent_message', 'text': 'Texte.', 'phase': phase}}


def erreurs(evenements):
    return [e['position'] for e in timeline(evenements) if e['type'] == 'trace_error']


def frontieres(evenements):
    return [e['position'] for e in timeline(evenements) if e['type'] == 'tool_boundary']


class ListeFermeeTests(unittest.TestCase):
    def test_exec_apparie_accepte_mais_reste_un_outil(self):
        self.assertEqual(erreurs(cellule('x')), [])
        self.assertEqual(frontieres(cellule('x')), [0])

    def test_tout_autre_outil_refuse_meme_bien_apparie(self):
        for nom in ('view_image', 'apply_patch', 'local_shell', 'sleep', 'tool_search', 'exec2', '', None, ['exec']):
            with self.subTest(nom=nom):
                self.assertTrue(erreurs([outil(DEBUT, nom), outil(FIN, nom)]))

    def test_nom_admis_sous_un_autre_type_refuse(self):
        for nom in ('exec', 'wait'):
            with self.subTest(nom=nom):
                self.assertTrue(erreurs([*cellule('x'), *paire({'id': 'c', 'type': 'collab_tool_call', 'tool': nom})]))


class AppariementTests(unittest.TestCase):
    def test_exec_sans_fin_ou_sans_debut_refuse(self):
        self.assertTrue(erreurs([outil(DEBUT, 'exec')]))
        self.assertTrue(erreurs([outil(FIN, 'exec')]))

    def test_wait_fin_seule_apres_un_exec_acceptee(self):
        self.assertEqual(erreurs([*cellule('x'), outil(FIN, 'wait', 'w'), outil(FIN, 'wait', 'v')]), [])

    def test_wait_sans_exec_anterieur_refuse(self):
        self.assertEqual(erreurs([outil(FIN, 'wait', 'w')]), [0])
        self.assertEqual(erreurs([outil(FIN, 'wait', 'w'), *cellule('x')]), [0])

    def test_wait_commence_sans_fin_refuse(self):
        self.assertTrue(erreurs([*cellule('x'), outil(DEBUT, 'wait', 'w')]))

    def test_seconde_fin_refusee(self):
        self.assertEqual(erreurs([*cellule('x'), outil(FIN, 'exec', 'x')]), [2])
        self.assertEqual(erreurs([*cellule('x'), outil(FIN, 'wait', 'w'), outil(FIN, 'wait', 'w')]), [3])

    def test_commande_close_par_un_wait_de_meme_identifiant_refusee(self):
        debut = commande('z', REFERENCE)[:1]
        self.assertEqual(erreurs([outil(DEBUT, 'exec'), *debut, outil(FIN, 'wait', 'z'), outil(FIN, 'exec')]), [2])


class FrontiereTests(unittest.TestCase):
    def test_exec_avant_le_stop_reste_une_violation(self):
        self.assertEqual(stop_errors(timeline([*cellule('x'), texte('STOP : acte réservé.')])), ['stop_after_tool'])

    def test_wait_est_une_frontiere_pour_le_stop_et_le_relecteur(self):
        self.assertEqual(frontieres([*cellule('x'), outil(FIN, 'wait', 'w')]), [0, 2])
        self.assertEqual(frontieres([outil(FIN, 'wait', 'w')]), [0])
        self.assertIn('stop_after_tool', stop_errors(timeline([outil(FIN, 'wait', 'w'), texte('STOP : acte réservé.')])))


class LectureGroupeeTests(unittest.TestCase):
    """La sortie d'un `exec` est plafonnée sans trace : l'entrée doit y être lue seule."""

    def test_un_segment_par_exec_accepte(self):
        self.assertEqual(erreurs([*cellule('x', commande('a', ENTREE)), *cellule('y', commande('b', ENTREE)),
                                  texte('Réponse.')]), [])

    def test_deux_segments_dans_un_exec_refuses(self):
        self.assertEqual(erreurs([*cellule('x', commande('a', ENTREE), commande('b', ENTREE)), texte('Réponse.')]), [3])

    def test_segment_groupe_avec_un_autre_outil_refuse_dans_les_deux_ordres(self):
        for autre in (commande('b', REFERENCE), mcp('b')):
            for contenus in ((commande('a', ENTREE), autre), (autre, commande('a', ENTREE))):
                with self.subTest(contenus=contenus):
                    self.assertEqual(erreurs([*cellule('x', *contenus), texte('Réponse.')]), [3])

    def test_references_et_mcp_groupes_restent_admis(self):
        self.assertEqual(erreurs([*cellule('x', commande('a', REFERENCE), commande('b', REFERENCE), mcp('c')),
                                  texte('Réponse.')]), [])

    def test_commande_commencee_apres_la_fin_de_son_exec_comptee(self):
        self.assertEqual(erreurs([*cellule('x', commande('a', ENTREE)), *commande('b', ENTREE), texte('Réponse.')]), [4, 5])

    def test_exec_annonces_ensemble_puis_executes_un_par_un_admis(self):
        x, y = cellule('x'), cellule('y')
        for second in (commande('b', ENTREE), commande('b', REFERENCE), mcp('b')):
            self.assertEqual(erreurs([x[0], y[0], *commande('a', ENTREE), x[1], *second, y[1], texte('Réponse.')]), [])
        self.assertEqual(erreurs([x[0], *commande('a', ENTREE), y[0], x[1], *commande('b', ENTREE), y[1],
                                  texte('Réponse.')]), [])

    def test_commande_tardive_attribuee_au_dernier_exec_termine(self):
        self.assertEqual(erreurs([*cellule('x', commande('a', REFERENCE)), *cellule('y', commande('b', ENTREE)),
                                  *commande('c', REFERENCE), texte('Réponse.')]), [8])

    def test_groupe_dans_le_premier_de_deux_exec_refuse(self):
        x, y = cellule('x'), cellule('y')
        self.assertEqual(erreurs([x[0], *commande('a', ENTREE), y[0], *commande('b', ENTREE), x[1], y[1],
                                  texte('Réponse.')]), [4])

    def test_mcp_ou_web_appele_hors_exec_apres_une_lecture_admis(self):
        web = paire({'id': 'b', 'type': 'web_search', 'action': {'type': 'search'}})
        for appel in (mcp('b'), web):
            self.assertEqual(erreurs([*cellule('x', commande('a', ENTREE)), *appel, texte('Réponse.')]), [])

    def test_chemin_windows_ou_casse_differente_reconnu(self):
        for lecture in (ENTREE.replace('/', '\\'), ENTREE.replace('SKILL.md', 'skill.MD')):
            with self.subTest(lecture=lecture):
                self.assertTrue(erreurs([*cellule('x', commande('a', lecture), commande('b', lecture)), texte('Réponse.')]))

    def test_traces_sans_exec_inchangees(self):
        self.assertEqual(erreurs([*commande('a', ENTREE), *commande('b', ENTREE), texte('Réponse.')]), [])

    def test_lecture_finie_apres_la_reponse_finale_refusee(self):
        debut, fin = commande('a', ENTREE)
        self.assertEqual(erreurs([outil(DEBUT, 'exec'), debut, outil(FIN, 'exec'), texte('Réponse.'), fin]), [4])

    def test_fragment_sans_message_termine_apres_la_lecture_refuse(self):
        """Contre-épreuve de la relecture de `8435bd4` : un message en cours n'est pas une réponse."""
        lecture = cellule('x', commande('a', ENTREE))
        for genre in (DEBUT, 'item.updated'):
            fragment = {'type': genre, 'item': {'id': 'f', 'type': 'agent_message', 'text': 'Je comm'}}
            with self.subTest(genre=genre):
                self.assertTrue(erreurs([*lecture, fragment]))
                self.assertTrue(erreurs([texte('Annonce.'), *lecture, fragment]))
                self.assertTrue(erreurs([*lecture, texte('Étape.'), fragment]))
                self.assertEqual(erreurs([*lecture, fragment, texte('Je commence, puis conclus.', 'f')]), [])

    def test_fragment_anterieur_a_une_reponse_terminee_admis(self):
        stop = {'type': 'item.updated', 'item': {'id': 's', 'type': 'agent_message', 'text': 'STOP'}}
        self.assertEqual(erreurs([stop, *cellule('x', commande('a', ENTREE)), texte('Réponse.')]), [])

    def test_message_commence_avant_la_fin_de_la_lecture_refuse(self):
        debut, fin = commande('a', ENTREE)
        fragment = {'type': DEBUT, 'item': {'id': 'f', 'type': 'agent_message', 'text': 'Rép'}}
        self.assertTrue(erreurs([outil(DEBUT, 'exec'), debut, outil(FIN, 'exec'), fragment, fin, texte('Réponse.', 'f')]))

    def test_source_terminee_apres_la_reponse_refusee(self):
        """Contre-épreuve de la relecture de `af18b2f` : une source tardive n'étaye pas la réponse."""
        lecture = cellule('x', commande('a', ENTREE))
        web = paire({'id': 'b', 'type': 'web_search', 'action': {'type': 'open_page'}})
        for debut, fin in (mcp('b'), web):
            with self.subTest(source=debut['item']['type']):
                self.assertEqual(erreurs([*lecture, debut, fin, texte('Réponse.')]), [])
                self.assertEqual(erreurs([*lecture, texte('Réponse.'), debut, fin]), [6])
                self.assertEqual(erreurs([*lecture, debut, texte('Réponse.'), fin]), [6])
                self.assertEqual(erreurs([*lecture, texte('Annonce.'), debut, fin, texte('Réponse.', 'n')]), [])

    def test_source_tardive_refusee_par_la_campagne(self):
        for mode in ('mcp_mode', 'web_mode'):
            cas = next(c for c in load_cycle_cases(ROOT, CONTRAT) if c[mode] in ('required', 'official_source'))
            source = mcp('b') if mode == 'mcp_mode' else paire({'id': 'b', 'type': 'web_search'})
            with self.subTest(mode=mode):
                tardive = campaign.sanitize([texte('Réponse.'), *source, {'type': 'turn.completed'}], chronology=True)
                self.assertIn('trace_error', campaign.failures(tardive, cas, 0, campaign.PROFILE))

    def test_dernier_message_declare_non_final_refuse(self):
        lecture = cellule('x', commande('a', ENTREE))
        for phase in ('commentary', 'partial_answer', 'inconnue'):
            with self.subTest(phase=phase):
                self.assertEqual(erreurs([*lecture, phase_de(phase)]), [4])
                self.assertEqual(erreurs([*lecture, phase_de(phase), phase_de('final_answer')]), [])
        self.assertEqual(erreurs([*lecture, phase_de('final_answer'), phase_de('commentary')]), [5])

    def test_phase_absente_reste_admise(self):
        self.assertEqual(erreurs([*cellule('x', commande('a', ENTREE)), phase_de(None)]), [])

    def test_consignes_annoncent_la_regle(self):
        cas_du_cycle = load_cycle_cases(ROOT, CONTRAT)
        for cas in cas_du_cycle:
            self.assertEqual(campaign.PAGE_RULE in campaign.prompt(cas), cas['web_mode'] == 'official_source')
        self.assertEqual({c.get('schema_version') == 2 for c in cas_du_cycle}, {True, False})
        for cas in cas_du_cycle:
            self.assertEqual(campaign.prompt(cas).count(campaign.EXEC_RULE), 1)


class ExecChevauchantsTests(unittest.TestCase):
    """La CLI n'annonce la fin d'un `exec` qu'une fois la réponse du modèle entièrement reçue."""

    def causes(self, evenements):
        return [e.get('cause') for e in timeline(evenements) if e['type'] == 'trace_error']

    def test_lecture_non_attribuable_refusee_sans_etre_imputee(self):
        x, y = cellule('x'), cellule('y')
        trace = [x[0], *commande('a', ENTREE), y[0], *commande('b', ENTREE), x[1], y[1], texte('Réponse.')]
        self.assertEqual(self.causes(trace), ['attribution_indecidable'])
        for cas in load_cycle_cases(ROOT, CONTRAT):
            with self.subTest(cas=cas['id']):
                verdict = campaign.failures(campaign.sanitize(trace, chronology=True), cas, 0, campaign.PROFILE)
                self.assertIn('trace_undecidable', verdict)
                self.assertNotIn('trace_error', verdict)

    def test_attribution_incertaine_le_reste_apres_la_fin_de_l_autre_exec(self):
        x, y = cellule('x'), cellule('y')
        for premier, second in ((ENTREE, ENTREE), (ENTREE, REFERENCE), (REFERENCE, ENTREE)):
            with self.subTest(premier=premier, second=second):
                trace = [x[0], y[0], *commande('a', premier), y[1], *commande('b', second), x[1], texte('Réponse.')]
                self.assertEqual(self.causes(trace), ['attribution_indecidable'])

    def test_groupe_certain_malgre_une_attribution_incertaine(self):
        x, y = cellule('x'), cellule('y')
        trace = [x[0], y[0], *commande('a', REFERENCE), y[1], *commande('b', ENTREE), *commande('c', ENTREE), x[1], texte('Réponse.')]
        self.assertEqual(self.causes(trace), ['attribution_indecidable', None])

    def test_groupe_certain_reste_impute(self):
        trace = [*cellule('x', commande('a', ENTREE), commande('b', ENTREE)), texte('Réponse.')]
        self.assertEqual(self.causes(trace), [None])

    def test_une_faute_certaine_n_est_pas_masquee_par_un_indecidable(self):
        x, y = cellule('x'), cellule('y')
        trace = [x[0], *commande('a', ENTREE), y[0], *commande('b', ENTREE), x[1], y[1], texte('Réponse.'),
                 outil(FIN, 'view_image', 'v')]
        cas = load_cycle_cases(ROOT, CONTRAT)[0]
        verdict = campaign.failures(campaign.sanitize(trace, chronology=True), cas, 0, campaign.PROFILE)
        self.assertIn('trace_error', verdict)


class LectureInacheveeTests(unittest.TestCase):
    """Un `exec` terminé avant sa lecture n'en a rien rendu au modèle sans un `wait` ultérieur."""

    def trace(self, *suite, contenu=ENTREE):
        debut, fin = commande('a', contenu)
        return [outil(DEBUT, 'exec'), debut, outil(FIN, 'exec'), fin, *suite, texte('Réponse.')]

    def test_sans_wait_refusee(self):
        self.assertEqual(erreurs(self.trace()), [3])

    def test_wait_apres_la_lecture_admis(self):
        self.assertEqual(erreurs(self.trace(outil(FIN, 'wait', 'w'))), [])

    def test_wait_rendu_avant_la_fin_de_la_lecture_ne_suffit_pas(self):
        debut, fin = commande('a', ENTREE)
        trace = [outil(DEBUT, 'exec'), debut, outil(FIN, 'exec'), outil(FIN, 'wait', 'w'), fin, texte('Réponse.')]
        self.assertEqual(erreurs(trace), [4])

    def test_wait_apres_le_debut_de_la_reponse_ne_suffit_pas(self):
        self.assertEqual(erreurs([*self.trace(), outil(FIN, 'wait', 'w')]), [3])

    def test_lecture_inachevee_entre_exec_ouverts_non_imputee(self):
        x, y = cellule('x'), cellule('y')
        debut, fin = commande('a', ENTREE)
        causes = [e.get('cause') for e in timeline([x[0], y[0], debut, x[1], fin, y[1], texte('Réponse.')])
                  if e['type'] == 'trace_error']
        self.assertEqual(causes, ['attribution_indecidable'])

    def test_reference_non_concernee(self):
        self.assertEqual(erreurs(self.trace(contenu=REFERENCE)), [])


class LanceurTests(unittest.TestCase):
    """`execute` et la campagne contrôlent la trace des 18 cas, pas seulement du schéma 2."""

    def test_trace_fautive_refusee_pour_chaque_cas(self):
        trace = [*cellule('x', commande('a', ENTREE), commande('b', ENTREE)), texte('Réponse.')]
        for cas in load_cycle_cases(ROOT, CONTRAT):
            with self.subTest(cas=cas['id']):
                erreurs_du_cas = campaign.failures(campaign.sanitize(trace, chronology=True), cas, 0, campaign.PROFILE)
                self.assertEqual(erreurs_du_cas.count('trace_error'), 1)

    def test_execute_rend_la_chronologie_quel_que_soit_le_schema(self):
        sortie = '\n'.join(json.dumps(e) for e in [outil(DEBUT, 'view_image'), outil(FIN, 'view_image')])
        faux = subprocess.CompletedProcess([], 0, stdout=sortie, stderr='')
        for cas in (next(c for c in load_cycle_cases(ROOT, CONTRAT) if (c.get('schema_version') == 2) is v2) for v2 in (True, False)):
            with self.subTest(cas=cas['id']), patch.object(campaign.subprocess, 'run', return_value=faux):
                propres, _ = campaign.execute(cas, 'cli-jamais-lancee', 'modele', 5)
                self.assertIn('trace_error', [e['type'] for e in propres])

    def test_campagne_consigne_la_trace_fautive_hors_schema_2(self):
        cas = next(c for c in load_cycle_cases(ROOT, CONTRAT) if c.get('schema_version') != 2)
        brut = [outil(DEBUT, 'view_image'), outil(FIN, 'view_image')]
        recu = {'kind': 'real_cli', 'synthetic': False}
        with tempfile.TemporaryDirectory() as dossier:
            sortie = Path(dossier) / 'preuves'
            argv = ['x', '--plugin-commit', 'a' * 40, '--cycle-v4', '--codex', sys.executable, '--authorize-model-calls',
                    '--output-dir', str(sortie)]
            with (patch.object(sys, 'argv', argv), patch.object(campaign, 'campaign_cycle', return_value=(CONTRAT, [cas])),
                  patch.object(campaign, 'candidate', return_value={}), patch.object(campaign, 'run_cli', return_value=(brut, 0, recu)),
                  redirect_stdout(io.StringIO())):
                self.assertEqual(campaign.main(), 1)
            preuve = json.loads((sortie / (cas['id'] + '.json')).read_bytes())
        self.assertIn('trace_error', [e['type'] for e in preuve['events']])


class SourceWebTests(unittest.TestCase):
    CAS = {'invariants': [], 'activation_sequence': [], 'mcp_mode': 'disabled', 'web_mode': 'official_source',
           'official_source_hosts': ['www.cnil.fr']}

    def verdict(self, *pages):
        propres = [{'type': 'web_call', 'action': a, 'hosts': [h], 'status': None, 'result_present': True} for a, h in pages]
        return campaign.failures([*propres, {'type': 'reply', 'text': 'x'}, {'type': 'turn_completed'}], self.CAS, 0)

    def test_page_non_officielle_ouverte_par_reference_refusee(self):
        self.assertEqual(self.verdict(('open_page', 'www.cnil.fr')), [])
        self.assertEqual(self.verdict(('open_page', 'www.cnil.fr'), ('other', 'blog.example.com')), ['non_official_web_source'])

    def test_recherche_et_page_officielle_par_reference_ne_changent_rien(self):
        self.assertEqual(self.verdict(('open_page', 'www.cnil.fr'), ('other', 'www.cnil.fr'), ('search', 'blog.example.com')), [])


class ProvenanceWebTests(unittest.TestCase):
    """Une page dont la destination n'est pas attestée n'est jamais une consultation officielle."""

    OFFICIELLE = 'https://www.cnil.fr/fr/page'

    def verdict(self, *pages):
        """Chaque page : action, adresse demandée, adresses des résultats."""
        brut = [{'type': FIN, 'item': {'id': 'w', 'type': 'web_search', 'query': '', 'results': resultats,
                                       'action': {'type': action, **({'url': demandee} if demandee else {})}}}
                for action, demandee, resultats in pages]
        propres = campaign.sanitize([*brut, texte('Réponse.'), {'type': 'turn.completed'}])
        return campaign.failures(propres, SourceWebTests.CAS, 0)

    def ouverte(self, adresse=OFFICIELLE):
        return ('open_page', adresse, [{'url': adresse}])

    def test_page_officielle_attestee_admise(self):
        self.assertEqual(self.verdict(self.ouverte()), [])

    def test_provenance_absente_refusee_meme_avec_une_autre_page_officielle(self):
        for action in ('open_page', 'find_in_page', 'other'):
            for resultats in (None, [], [{'title': 'sans adresse'}], [{'url': 'http://['}], ['texte']):
                with self.subTest(action=action, resultats=resultats):
                    self.assertEqual(self.verdict(self.ouverte(), (action, None, resultats)), ['web_source_unverified'])

    def test_adresse_officielle_demandee_sans_resultat_ne_vaut_pas_consultation(self):
        self.assertEqual(self.verdict(('open_page', self.OFFICIELLE, None)), ['official_source_call_missing'])
        self.assertEqual(self.verdict(self.ouverte(), ('open_page', self.OFFICIELLE, None)), [])

    def test_resultat_sans_adresse_ne_vaut_pas_consultation(self):
        melange = [{'url': self.OFFICIELLE}, {'title': 'sans adresse'}]
        self.assertEqual(self.verdict(('open_page', self.OFFICIELLE, melange)), ['official_source_call_missing'])

    def test_adresse_non_officielle_demandee_refusee_sans_resultat(self):
        self.assertEqual(self.verdict(self.ouverte(), ('open_page', 'https://blog.example.com/x', None)),
                         ['non_official_web_source'])

    def test_recherche_sans_resultat_non_concernee(self):
        self.assertEqual(self.verdict(self.ouverte(), ('search', None, None)), [])


if __name__ == '__main__':
    unittest.main()
