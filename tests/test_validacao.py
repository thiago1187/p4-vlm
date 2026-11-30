"""Nove casos de validação de JSON; não medem acurácia do VLM."""
import copy
import unittest

from analise import validar_resultado


BASE = {"status": "ok", "alimentos": [{"nome": "Arroz", "porcao_g": 100, "kcal": 130}],
        "kcal_total": 130, "confianca": "media", "nao_identificados": [],
        "observacao": "Valores aproximados."}


class ValidacaoJSON(unittest.TestCase):
    def test_aceita_resposta_completa(self):
        self.assertEqual(validar_resultado(copy.deepcopy(BASE)), BASE)

    def test_recalcula_soma_incorreta(self):
        d = copy.deepcopy(BASE)
        d["kcal_total"] = 500
        r = validar_resultado(d)
        self.assertEqual(r["kcal_total"], 130)
        self.assertIn("recalculado", r["observacao"])

    def test_rejeita_numero_negativo(self):
        d = copy.deepcopy(BASE)
        d["alimentos"][0]["porcao_g"] = -1
        with self.assertRaises(ValueError):
            validar_resultado(d)

    def test_rejeita_booleano_como_calorias(self):
        d = copy.deepcopy(BASE)
        d["alimentos"][0]["kcal"] = True
        with self.assertRaises(ValueError):
            validar_resultado(d)

    def test_rejeita_campo_ausente(self):
        d = copy.deepcopy(BASE)
        del d["confianca"]
        with self.assertRaises(ValueError):
            validar_resultado(d)

    def test_rejeita_status_desconhecido(self):
        d = copy.deepcopy(BASE)
        d["status"] = "perfeito"
        with self.assertRaises(ValueError):
            validar_resultado(d)

    def test_estimativa_ausente_remove_total(self):
        d = copy.deepcopy(BASE)
        d["alimentos"][0]["kcal"] = None
        r = validar_resultado(d)
        self.assertIsNone(r["kcal_total"])
        self.assertEqual((r["status"], r["confianca"]), ("parcial", "baixa"))

    def test_aceita_imagem_sem_comida(self):
        d = copy.deepcopy(BASE)
        d.update(status="sem_alimentos", alimentos=[], kcal_total=None)
        self.assertEqual(validar_resultado(d)["confianca"], "baixa")

    def test_rejeita_calorias_em_imagem_sem_comida(self):
        d = copy.deepcopy(BASE)
        d.update(status="sem_alimentos", alimentos=[], kcal_total=0)
        with self.assertRaises(ValueError):
            validar_resultado(d)


if __name__ == "__main__":
    unittest.main()
