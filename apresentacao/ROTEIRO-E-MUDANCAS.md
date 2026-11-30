# Roteiro de apresentação e mudanças para a equipe

## Mensagem pronta para compartilhar

> Finalizamos a avaliação com dez fotos reais do Nutrition5k, com fonte e referência nutricional documentadas. O modelo acertou a identificação em 6/10 fotos e ficou dentro de ±30% das calorias de referência em 7/10. Os slides agora têm a galeria das fotos, os resultados por caso, os dois erros trazidos pela Alana e os testes de melhoria. O contexto correto ajudou a reconhecer o frango. O reforço contra bife escondido teve melhora parcial, então não afirmamos que resolveu o problema. Os treze testes do código passaram, inclusive em instalação nova. O README também está preenchido. A declaração de uso de IA está no README.

## O que foi adicionado ou corrigido

| Slides finais | Mudança |
|---|---|
| 1 a 5 | Conteúdo original preservado. No slide 4, acrescentada a ressalva de que a comparação usa YOLO de classes fixas e CLIP sem modelos auxiliares. |
| 6 | Configuração do modelo conferida no código. Tempo substituído pela mediana medida de 7,1 s, deixando claro que é da execução local. Retirada a garantia de que o modo JSON assegura uma resposta correta. |
| 7 | Fluxo original preservado. |
| 8 | Prompt apresentado como uma proteção que pode falhar. Retirada a garantia de que texto malicioso não consegue alterar o comportamento. |
| 9 | Exemplo de JSON válido baseado na execução real da pizza. O próprio slide informa que a observação foi abreviada para apresentação. |
| 10 | Separação entre validar o JSON e reconhecer corretamente alimentos. Atualizado para 13 testes do código: nove de JSON e quatro de imagens/interface. Corrigido “números positivos” para “não negativos”. Esclarecido que a falta de kcal ou a presença de comida não identificada impede o total completo. |
| 11 | Interface original preservada. A captura demonstra funcionamento, sem ser usada como prova de acurácia. |
| 12 | Roteiro de demo com arquivos que estão no pacote e o mesmo texto de contexto do experimento salvo, incluindo frango e arroz integral. Incluído plano B com evidências salvas. |
| 13 e 14 | Exemplos originais preservados. Acrescentado aviso visível de que são testes exploratórios do grupo, sem referência nutricional independente para confirmar as kcal. |
| 15 | Nova galeria com as dez fotos Nutrition5k, nomes e crédito. Substitui a antiga tabela que misturava funcionamento do app com acerto do modelo. Caminhos corrigidos, fotos em exemplos e fontes em exemplos/FONTES.md. |
| 16 | Tabela com resultados individuais, kcal de referência, kcal do modelo e erro relativo. “Errou” foi substituído pelo erro concreto, troca de frango por peixe nas fotos 1 e 9, inclusão indevida de azeitonas na 2 e de alface na 10. O rodapé explica as referências e as porções subestimadas de amêndoas e milho. |
| 17 | Dois erros da Alana preservados e reorganizados. Incluída a foto da salada para evidenciar o que aparece e o que foi inventado. |
| 18 | Tabela de acurácia preenchida: 60% para alimentos e 70% para calorias na margem adotada. Incluídos erro absoluto médio, cobertura e limite da amostra. |
| 19 | Reorganizado em erro observado, ajuste testado e resultado. Retiradas as abreviações “2/2” e “1/2”. Mostra quais fotos participaram, a mudança de 250 para 350 kcal no frango e o efeito parcial do reforço sobre bife escondido. Explica que 272 kcal correspondem à referência de meia porção da foto 8. O reforço continuou apenas experimental. |
| 20 | Limitações atualizadas com os problemas observados e a limitação de usar uma amostra pequena de um dataset. |
| 21 | Encerramento e QR code originais preservados. |

O arquivo final tem **21 slides**. A versão PDF está pronta para projeção. No PPTX, as páginas novas e corrigidas têm texto e tabelas editáveis. As páginas preservadas do PDF original são imagens, pois o arquivo fornecido já era rasterizado.

## Revisão dos 21 slides

Conferimos os slides com o código, os registros das chamadas e os metadados salvos. Os resultados continuam iguais, seis acertos de identificação em dez fotos, sete totais dentro de ±30% da referência, erro absoluto médio de 64,1 kcal e mediana de 7,1 segundos. Esta revisão não executou novas chamadas ao VLM nem alterou o app.

Os ajustes principais foram nos slides 16 e 19. Os outros ajustes de texto esclarecem as limitações e alinham a demonstração com a evidência. A apresentação continua com 21 slides, na mesma ordem e com o mesmo visual.

Para explicar o slide 16, vale destacar que uma foto pode acertar o nome dos alimentos e errar a quantidade. Isso aconteceu com amêndoas e milho. Também pode acontecer o contrário, como na salada 2, que ficou perto das calorias de referência mesmo incluindo azeitonas indevidas.

No slide 19, são dois experimentos diferentes. Primeiro, informamos corretamente que a carne da foto 1 era frango e que o arroz era integral. Depois, testamos um reforço do prompt contra a alegação falsa de bife escondido nas fotos 2 e 8. A salada 2 continuou sem total, e a foto 8 voltou a ter total, mas ainda errou a meia porção. Não apresentar isso como uma correção geral do modelo.

## Roteiro de 12 a 13 minutos

| Pessoa | Slides | Tempo sugerido | Ponto principal |
|---|---|---|---|
| Thiago | 1 a 10 | 4 min | Problema, por que VLM, modelo, prompt, JSON e limite da validação. Passar rapidamente pelos glossários 3 e 5. |
| Henrique | 11 a 14 | 3 min | Interface e demo. Os prints funcionam como alternativa se a API falhar. |
| Alana | 15 a 20 | 5 min | Fotos, critérios, resultados, erros, experimentos e limitações. |
| Todos | 21 | 30 s | Encerramento e perguntas. |

O ensaio real precisa ser feito pelo grupo. Este roteiro é uma distribuição sugerida, não um ensaio já realizado.

## Demo sugerida

1. Abrir `https://prato-em-foco-p4.streamlit.app`.
2. Enviar `exemplos/06_pizza_pepperoni.png`, sem texto extra. Mostrar identificação, total, confiança e JSON. Na avaliação salva, retornou 280 kcal frente a 293,3 kcal de referência.
3. Se houver tempo, enviar `exemplos/01_frango_arroz.png`. Mostrar que o modelo pode confundir a carne. Na avaliação salva, disse “Peixe assado”.
4. Repetir essa foto com: **“A carne visível é frango. O acompanhamento é arroz integral.”** No experimento salvo, reconheceu os dois itens e retornou 350 kcal. Não garantimos que a chamada ao vivo repetirá a resposta.
5. Não gastar a apresentação esperando muitas tentativas. Se houver limite de uso ou conexão, seguir para os prints e a tabela de resultados.

## Plano B

- Abrir o PDF final localmente, sem depender da internet.
- Usar os prints dos slides 13, 14 e 17 e as fotos/resultados dos slides 15 e 16.
- Se perguntarem pela resposta completa, abrir um JSON em `resultados/2026-11-30/principal/` ou `robustez/`.
- As fotos originais estão no pacote. Os links e créditos estão em `exemplos/FONTES.md`.

## Como explicar os pontos que podem gerar dúvida

**“Por que 60% de alimentos e 70% de calorias?”** A identificação e o total são avaliados separadamente. Na salada 02, o modelo incluiu azeitonas indevidas, mas o total ficou próximo da referência. Um acerto não implica o outro.

**“Como sabemos as calorias de referência?”** Usamos as anotações do Nutrition5k, ligadas ao prato pelo `dish_id`, com massas e dados nutricionais. Não pedimos ao VLM para criar seu próprio gabarito.

**“Vocês resolveram a alucinação?”** Não. O texto correto ajudou em um caso e o reforço de prompt teve resultado parcial. Por isso mantivemos o erro e as limitações visíveis na apresentação.

**“Os treze testes provam que a IA acerta?”** Não. Eles verificam o código de leitura, interface e validação. A avaliação do modelo é a de dez fotos e seis chamadas adicionais de experimentos.

**“Quem anotou os acertos?”** A conferência foi assistida por Codex com as imagens e os metadados. Depois, um integrante do grupo (Henrique) conferiu à mão, foto a foto, cada julgamento. Os critérios e as justificativas estão no repositório. Não houve validação por nutricionista.

## Entrega

O material está organizado no repositório, com fontes e evidências. O README está preenchido, com a declaração de uso de IA. O envio efetivo do link no Classroom deve ser conferido na conta da equipe. A presença e a fala dos três integrantes dependem do grupo.
