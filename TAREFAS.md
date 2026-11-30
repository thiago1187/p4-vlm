# P4 · Plano de trabalho: calorias do prato

**Apresentação:** segunda, 30/11/2026, presencial, 10 a 15 min. Vale o estado do repositório nessa data.
**Nota:** 30% originalidade · 30% app com VLM · 40% apresentação (todos presentes e falando).

## Quem faz o quê (sugestão: troquem à vontade)
| Parte | Responsável | Apresenta |
|---|---|---|
| Modelo e prompt | Thiago | Problema, usuário, por que VLM, prompt e JSON |
| Interface | Henrique | Demo ao vivo e por que Streamlit |
| Testes e documentação | Alana | Acurácia, erros reais e limitações |

## O que precisa estar entregue em 30/11
- [ ] Link do repositório GitHub no Classroom
- [x] `README.md` (redigido com auxílio de IA e revisado pelo grupo, conforme a declaração): problema, usuário, modelo/API, como rodar, por que Streamlit, declaração de uso de IA
- [x] `app.py` + `requirements.txt` + `.env.example` (sem chave!)
- [x] Prints ou vídeo curto do app
- [x] Tabela de avaliação com 5+ fotos reais (`avaliacao.csv`)
- [x] Slides
- [ ] Apresentação com demo ao vivo, prompt, JSON e pelo menos 2 erros reais do modelo

---

## Parte 0 · Preparação (todos, ter 24)
- [x] Repositório criado e base do app pronta (`vlm_client.py`, `app.py`, `avaliar.py`)
- [x] Conexão com o Groq testada (`qwen/qwen3.8-27b`)
- [x] Cada um cria sua chave em console.groq.com e o próprio `.env` (copiando o `.env.example`)
- [ ] Henrique e Alana aceitam o convite do repositório (já enviado)
- [x] Cada um roda o app no próprio computador (passo a passo no fim)

## Parte 1 · Proposta (todos, ter 24 a qua 25)
- [x] Escrever a frase: *"Para <usuário>, que precisa <tarefa>, o app recebe <imagem> e devolve <saída>"*
- [x] Definir o diferencial: texto complementar ("comi só metade") + o app dizer quando não sabe
- [x] Escrever o argumento "por que VLM e não YOLO ou CLIP"

## Parte 2 · Modelo e prompt (Thiago, qua 25 a qui 26)
- [x] Trocar o prompt genérico de `prompts.py` pelo de calorias (alimentos, porção, kcal, total, confiança, observação)
- [x] Regras no prompt de sistema: não inventar ingredientes, marcar o que não identificou, deixar claro que é estimativa
- [x] Usar o texto opcional do usuário no prompt
- [x] Validação: campos obrigatórios + total igual à soma dos alimentos
- [x] Testar com 3 ou 4 fotos até o JSON sair estável

## Parte 3 · Interface (Henrique, qua 25 a sex 27)
- [x] Campo de texto "informação extra" ao lado da foto
- [x] Tabela com alimento, porção e calorias + total em destaque
- [x] Aviso "resultado aproximado" e lista do que não foi identificado
- [x] JSON completo escondido em "ver detalhes"
- [x] Mensagens de erro claras (sem chave, sem internet, JSON inválido, limite de uso)
- [x] Prints ou vídeo curto do app funcionando

## Parte 4 · Testes (Alana, qua 25 a sex 27)
- [x] Fotos de teste em `exemplos/`: usamos dez fotos reais do Nutrition5k, com referência nutricional (ver `exemplos/FONTES.md`)
- [x] Avaliação executada com `avaliar_conjunto.py`; gabarito inicial do Codex, conferido à mão por Henrique
- [x] Critério: *alimentos* acertou se reconheceu os principais itens · *kcal_total* acertou se ficou até ±30%
- [x] `python avaliar.py acuracia` → tabela de acurácia por campo
- [x] Separar erros reais e testar correções (contexto correto e reforço de prompt, em `resultados/2026-11-30/robustez/`)
- [ ] Extra opcional: rodar a mesma foto 3 vezes e ver se as calorias mudam

## Parte 5 · README e slides (todos, sex 27 a sáb 28)
- [x] README redigido com auxílio de IA e revisado pelo grupo
- [x] Slides (gerados com IA e adaptados pelo grupo):
  1. Problema e usuário · 2. Por que VLM · 3. Prompt e JSON (Thiago)
  4. Demo ao vivo (Henrique)
  5. Acurácia · 6. Erros reais e o que fizemos · 7. Limitações (Alana)

## Parte 6 · Ensaio e entrega (todos, dom 29 a seg 30)
- [ ] Ensaio cronometrado (10 a 15 min)
- [x] Rodar o app do zero com `pip install -r requirements.txt` para garantir que funciona
- [ ] Último push e link no Classroom
- [ ] Plano B da demo: prints/vídeo, caso a internet ou a API falhe na hora

---

## Como rodar
```bash
pip install -r requirements.txt
cp .env.example .env   # cole sua GROQ_API_KEY no .env (nunca no .env.example)
streamlit run app.py
```
