
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from guia_cuidadores.core import GLOSSARY, demo, explain, grafico_svg
from guia_cuidadores.web import PAGINA

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestGuia(unittest.TestCase):
    def test_demo(self):
        r = demo()
        self.assertEqual(r["score"], 76)
        self.assertTrue(r["found"])
        self.assertEqual(r["term"], "respite")
    def test_aliases_trilingues(self):
        for termo in ("respiro", "mobilidade", "hidratación", "consulta", "rede de apoio", "medicación"):
            self.assertTrue(explain(termo, 3)["found"], termo)
    def test_desconhecido(self):
        r = explain("xyzzy", 2)
        self.assertFalse(r["found"])
        self.assertEqual(r["score"], 35)
    def test_valida_familiaridade(self):
        with self.assertRaises(ValueError):
            explain("respite", 9)
    def test_glossario_completo_trilingue(self):
        self.assertEqual(len(GLOSSARY), 6)
        for canon, (_a, exp, steps) in GLOSSARY.items():
            self.assertEqual(len(exp), 3, canon)
            for s in steps:
                self.assertEqual(len(s), 3, canon)
    def test_pagina_trilingue(self):
        for trecho in ("localStorage", "ara1166-lang", 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "Caregiver Guide", "Guia de Cuidadores", "Guía de Cuidadores"):
            self.assertIn(trecho, PAGINA)
        m = re.search(r'<script id="i18n" type="application/json">(.*?)</script>', PAGINA, re.S)
        dicts = json.loads(m.group(1))
        self.assertEqual(set(dicts["en"]), set(dicts["pt"]))
        self.assertEqual(set(dicts["en"]), set(dicts["es"]))
    def test_readmes(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            en = f.read()
        self.assertIn("README.pt-BR.md", en)
        self.assertIn("README.es.md", en)
        with open(os.path.join(ROOT, "README.pt-BR.md"), encoding="utf-8") as f:
            self.assertIn("profissional de saúde", f.read())
        with open(os.path.join(ROOT, "README.es.md"), encoding="utf-8") as f:
            self.assertIn("profesional de salud", f.read())
    def test_grafico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("Clarity", grafico_svg())

if __name__ == "__main__":
    unittest.main()
