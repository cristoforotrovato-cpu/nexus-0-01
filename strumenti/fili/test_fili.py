"""Prove del motore dei Fili (python3 -m unittest -v strumenti/fili/test_fili.py). Usa il radar di esempio, nessuna rete."""
import json, pathlib, re, sys, unittest

R = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / 'strumenti/fili'))
import fili


class Prove(unittest.TestCase):
    def setUp(self):
        self.items = json.loads((R / 'app/torre/test/radar-esempio.json').read_text())['schede']

    def test_concetti_validi(self):
        ids = [c['id'] for c in fili.CONC]
        self.assertEqual(len(ids), len(set(ids)))
        for c in fili.CONC:
            self.assertTrue(c['nome'] and c['app'])
            re.compile(c['re'])

    def test_ai_preposizione(self):
        # «ai» italiano non è IA; «AI» maiuscolo sì
        self.assertNotIn('ia', fili.concetti({'titolo': 'Novità ai lettori del mese'}))
        self.assertIn('ia', fili.concetti({'titolo': 'EU rules on AI agents'}))

    def test_stessi_fili_dell_app(self):
        # gli stessi 5 fili che la prova dell'app (smoke.js) vede sullo stesso esempio
        nomi = [o['nome'] for o in fili.calcola(self.items)]
        self.assertEqual(nomi[:5], ['IA', 'Clima', 'Salute', 'IA × Regole', 'IA × Privacy'])

    def test_niente_doppioni(self):
        out = fili.calcola(self.items)
        self.assertLessEqual(len(out), 8)
        self.assertTrue(all(o['segnali'] >= 2 for o in out))


if __name__ == '__main__':
    unittest.main()
