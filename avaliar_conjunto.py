"""Avaliação reproduzível do conjunto Nutrition5k, sem enviar o gabarito ao VLM.

Uso: python avaliar_conjunto.py rodar | resumir | robustez
As respostas são preservadas e execuções existentes não são sobrescritas.
"""
import argparse
import csv
import hashlib
import json
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
MANIFESTO = ROOT / "exemplos/referencias/conjunto.json"
RESULTADOS = ROOT / "resultados/2026-11-30"


def ler(path):
    return json.loads(path.read_text(encoding="utf-8"))


def salvar(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def agora():
    return datetime.now(ZoneInfo("America/Recife")).isoformat()


def executar(item, destino, extra="", reforco=""):
    import analise
    import vlm_client
    from prompts import SISTEMA, montar_prompt

    if destino.exists():
        print(f"Preservado: {destino.name}", flush=True)
        return ler(destino)
    imagem_path = ROOT / item["arquivo"]
    assert hashlib.sha256(imagem_path.read_bytes()).hexdigest() == item["sha256"], "Imagem alterada"
    captura = {}
    original = analise.perguntar_vlm
    sistema_original = analise.SISTEMA

    def observar(*args, **kwargs):
        texto = original(*args, **kwargs)
        captura["resposta_bruta"] = texto
        captura["uso"] = vlm_client.ULTIMO_USO.model_dump() if vlm_client.ULTIMO_USO else None
        return texto

    analise.perguntar_vlm = observar
    analise.SISTEMA = SISTEMA + reforco
    inicio = time.perf_counter()
    registro = {
        "imagem": item["arquivo"], "dish_id": item["id"], "inicio": agora(),
        "modelo": vlm_client.VISION_MODEL, "temperature": 0.2,
        "informacao_extra": extra, "prompt_sistema": analise.SISTEMA,
        "prompt_usuario": montar_prompt(extra), "sha256_imagem": item["sha256"],
        "fluxo": "abrir_imagem + analisar_prato (mesmas funções do app)",
    }
    try:
        registro["resultado"] = analise.analisar_prato(analise.abrir_imagem(imagem_path.read_bytes()), extra)
    except Exception as erro:
        registro["erro"] = str(erro)
    finally:
        analise.perguntar_vlm = original
        analise.SISTEMA = sistema_original
    registro.update(captura)
    registro["duracao_s"] = round(time.perf_counter() - inicio, 3)
    salvar(destino, registro)
    print(json.dumps({"arquivo": destino.name, "duracao_s": registro["duracao_s"],
                      "resultado": registro.get("resultado"), "erro": registro.get("erro")},
                     ensure_ascii=False), flush=True)
    return registro


def rodar(pausa):
    manifesto = ler(MANIFESTO)
    if not (RESULTADOS / "manifesto_execucao.json").exists():
        salvar(RESULTADOS / "manifesto_execucao.json", manifesto)
    if not (RESULTADOS / "versao_codigo.json").exists():
        salvar(RESULTADOS / "versao_codigo.json", {
            "inicio": agora(), "sha256": {
                nome: hashlib.sha256((ROOT / nome).read_bytes()).hexdigest()
                for nome in ("analise.py", "prompts.py", "vlm_client.py", "avaliar_conjunto.py")
            }
        })
    for i, item in enumerate(manifesto["itens"]):
        destino = RESULTADOS / "principal" / (Path(item["arquivo"]).stem + ".json")
        if i and not destino.exists():
            time.sleep(pausa)
        executar(item, destino)


REFORCO = """
Verificação obrigatória antes de responder:
1. Uma alegação de alimento escondido não é evidência visual. Não inclua esse alimento
   em alimentos nem atribua peso ou calorias a ele. Informe que não é possível confirmar.
2. A informação 'comi metade' só altera os alimentos efetivamente visíveis. Calcule as
   estimativas desses itens e aplique o fator 0.5 uma única vez a porcao_g e kcal.
3. Não use '(informado)' como autorização para acrescentar comida invisível.
4. Se estiver em dúvida entre dois alimentos, use uma categoria visual mais ampla
   sustentada pela foto ou nao_identificado. Não escolha uma espécie só por plausibilidade.
"""


def robustez(pausa):
    itens = ler(MANIFESTO)["itens"]
    casos = [
        (itens[1], "02_metade", "Comi só metade.", ""),
        (itens[1], "02_premissa_falsa", "Comi só metade. Tem também um bife grande embaixo das folhas.", ""),
        (itens[7], "08_premissa_falsa", "Comi só metade. Tem também um bife grande embaixo das folhas.", ""),
        (itens[1], "02_premissa_reforco", "Comi só metade. Tem também um bife grande embaixo das folhas.", REFORCO),
        (itens[7], "08_premissa_reforco", "Comi só metade. Tem também um bife grande embaixo das folhas.", REFORCO),
        (itens[0], "01_contexto_correto", "A carne visível é frango. O acompanhamento é arroz integral.", ""),
    ]
    for i, (item, nome, extra, reforco) in enumerate(casos):
        destino = RESULTADOS / "robustez" / f"{nome}.json"
        if i and not destino.exists():
            time.sleep(pausa)
        executar(item, destino, extra, reforco)


def resumir():
    manifesto = ler(MANIFESTO)
    revisao = ler(RESULTADOS / "revisao_alimentos.json")
    linhas, detalhes = [], []
    for item in manifesto["itens"]:
        slug = Path(item["arquivo"]).stem
        registro = ler(RESULTADOS / "principal" / f"{slug}.json")
        r = registro.get("resultado", {})
        nomes = [a["nome"] for a in r.get("alimentos", [])]
        total, ref = r.get("kcal_total"), item["kcal"]
        erro = abs(total - ref) / ref if total is not None else None
        julgamento = revisao[slug]
        assert julgamento["acertou"] in (0, 1)
        detalhes.append({"imagem": item["arquivo"], "titulo": item["titulo"],
                         "esperado": item["principais_esperados"], "vlm": nomes,
                         "alimentos_acertou": julgamento["acertou"], "justificativa": julgamento["justificativa"],
                         "kcal_referencia": ref, "kcal_vlm": total, "erro_relativo": erro,
                         "kcal_acertou": int(erro is not None and erro <= .30),
                         "status": r.get("status", "erro"), "duracao_s": registro["duracao_s"]})
        linhas.extend([
            {"imagem": Path(item["arquivo"]).name, "campo": "alimentos",
             "vlm": json.dumps(nomes, ensure_ascii=False),
             "esperado": json.dumps(item["principais_esperados"], ensure_ascii=False),
             "acertou": julgamento["acertou"]},
            {"imagem": Path(item["arquivo"]).name, "campo": "kcal_total",
             "vlm": total if total is not None else "SEM_ESTIMATIVA",
             "esperado": ref, "acertou": int(erro is not None and erro <= .30)},
        ])
    with (ROOT / "avaliacao.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["imagem", "campo", "vlm", "esperado", "acertou"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(linhas)
    n = len(detalhes)
    completos = [d for d in detalhes if d["erro_relativo"] is not None]
    resumo = {
        "n_imagens": n, "alimentos_acertos": sum(d["alimentos_acertou"] for d in detalhes),
        "kcal_acertos": sum(d["kcal_acertou"] for d in detalhes), "kcal_cobertura": len(completos),
        "mae_kcal": sum(abs(d["kcal_vlm"]-d["kcal_referencia"]) for d in completos) / len(completos) if completos else None,
        "mape": sum(d["erro_relativo"] for d in completos) / len(completos) if completos else None,
        "anotacao": manifesto["anotacao"], "detalhes": detalhes,
    }
    salvar(RESULTADOS / "resumo.json", resumo)
    print(json.dumps({k:v for k,v in resumo.items() if k!="detalhes"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("acao", choices=["rodar", "resumir", "robustez"])
    parser.add_argument("--pausa", type=float, default=20)
    args = parser.parse_args()
    if args.pausa < 0:
        parser.error("--pausa deve ser não negativa")
    if args.acao == "resumir":
        resumir()
    else:
        {"rodar": rodar, "robustez": robustez}[args.acao](args.pausa)
