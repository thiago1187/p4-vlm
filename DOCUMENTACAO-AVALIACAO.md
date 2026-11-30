# Prato em Foco: avaliação, evidências e melhorias

Avaliação realizada em **30/11/2026**, horário de Recife. Este documento reúne o que a equipe precisa saber para explicar os resultados. A visão geral do projeto e as instruções de execução estão no [README](README.md).

## Resultado que entra na apresentação

| Campo | Critério | Acertos | Total | Resultado |
|---|---|---:|---:|---:|
| Alimentos | Principais alimentos visíveis reconhecidos, sem troca ou inclusão indevida | 6 | 10 | 60% |
| Calorias | Erro relativo de até 30% em relação ao Nutrition5k | 7 | 10 | 70% |

- Total calórico disponível em 10/10 imagens.
- Erro absoluto médio: **64,1 kcal**.
- Erro percentual absoluto médio: **18,8%**. Essa medida é diferente da porcentagem de imagens dentro da margem de 30%.
- Tempo mediano: **7,1 segundos** por análise local. Não é uma garantia de tempo do app publicado.
- A amostra é pequena e selecionada por variedade. Esses percentuais descrevem somente essas dez fotos.

## De onde vieram as fotos

As dez fotos novas são do **Nutrition5k**, de Thames e colaboradores, apresentado na CVPR 2021. O conjunto oferece fotos reais, ingredientes, massas e anotações nutricionais. Os autores disponibilizam os dados sob **CC BY 4.0**.

- [Documentação e crédito oficial](https://github.com/google-research-datasets/Nutrition5k).
- [Artigo](https://arxiv.org/abs/2103.03375).
- [Licença](https://creativecommons.org/licenses/by/4.0/).
- [Relação de cada foto, URL, identificador e CSV de origem](exemplos/FONTES.md).
- [Manifesto com ingredientes, massas, valores de referência e SHA-256](exemplos/referencias/conjunto.json).
- [Dez linhas originais dos metadados](exemplos/referencias/metadados_originais.csv).

Os PNGs originais estão em `exemplos/`. Não foram gerados por IA nem editados. Todas as dez imagens constam da partição oficial de teste, preservada em `exemplos/referencias/rgb_test_ids.txt`. Isso não prova que o VLM nunca viu essas imagens em seu treinamento.

As fotos antigas do grupo, incluindo o bowl da Alana e os pratos de 765 e 580 kcal, vieram do PDF fornecido. A fonte externa original não foi informada. Elas continuam como exemplos exploratórios e **não entram nos dez casos nem nos percentuais acima**.

## Como a avaliação foi feita

1. Foram escolhidas dez fotos diferentes antes das chamadas ao modelo, variando preparação, composição, porção e dificuldade visual. Nenhuma foto final foi excluída por resposta ruim.
2. Os metadados forneceram a referência nutricional. O total de kcal é a anotação do dataset, derivada das massas e dos dados nutricionais. Não é uma estimativa visual nossa nem outra resposta do VLM.
3. Cada imagem passou uma vez pelas funções `abrir_imagem()` e `analisar_prato()`, as mesmas usadas no app, em execução local.
4. Modelo configurado: `qwen/qwen3.8-27b` via Groq. Temperature: `0.2`. O prompt e a validação de produção foram mantidos.
5. O modelo recebeu somente a imagem e o prompt normal. Não recebeu o nome do arquivo, lista esperada, peso de referência nem kcal de referência. O texto extra ficou vazio na avaliação principal.
6. As respostas brutas, resultados após validação, prompts, duração e uso de tokens foram salvos em `resultados/2026-11-30/principal/`.
7. A conferência visual e a comparação dos nomes foram assistidas por **Codex**, com apoio dos metadados. Depois, um integrante do grupo (Henrique) conferiu à mão, foto a foto, os julgamentos registrados. Não houve validação por nutricionista. O grupo deve conhecer esse limite ao apresentar.
8. Os julgamentos e justificativas estão em `revisao_alimentos.json`. O script gerou as vinte linhas de `avaliacao.csv`, duas por foto, e o resumo numérico.

### Critério de alimentos

O acerto é **por foto**, não por número de ingredientes. Uma imagem passa quando reconhece todos os componentes principais visíveis definidos no gabarito e não acrescenta uma identificação indevida. Sinônimos e categorias amplas são aceitos: por exemplo, “peixe” não precisa virar “salmão”, e “feijão verde” foi aceito como denominação de vagem. Temperos invisíveis, espécies de folhas e pequenas guarnições não precisam ser citados. Se o modelo escolhe especificar uma folha incorreta, essa inclusão pode reprovar o caso, como ocorreu na foto 10.

Durante a conferência em resolução completa, o pepino da foto 03 foi retirado dos itens obrigatórios: ele consta dos metadados, mas está encoberto por folhas. A anotação inicial ficou preservada em `manifesto_execucao.json`, e a revisão está descrita em `conjunto.json`. As imagens e as respostas não foram trocadas. Não seria justo exigir que o modelo identificasse um ingrediente escondido.

### Critério de calorias

`erro_relativo = abs(kcal_modelo - kcal_referencia) / kcal_referencia`

Acerto quando `erro_relativo <= 0.30`. Uma resposta sem total seria falha, mantendo o denominador de dez imagens. Todas produziram total nesta execução. O código arredonda o que exibe, mas a comparação usa a referência original.

**Total igual à soma dos itens comprova consistência aritmética, não precisão nutricional.** As duas medidas aparecem separadas nos slides e na tabela.

## Resultado de cada foto

| Foto | Alimentos | Kcal referência | Kcal modelo | Erro relativo | Kcal dentro de ±30% |
|---|---|---:|---:|---:|---|
| 01. Frango e arroz | Errou | 432,1 | 250,0 | 42,1% | Não |
| 02. Salada com grão-de-bico | Errou | 268,3 | 263,0 | 2,0% | Sim |
| 03. Peixe, vagem e salada | Acertou | 291,9 | 330,0 | 13,0% | Sim |
| 04. Ovos, bacon e brócolis | Acertou | 280,8 | 334,0 | 18,9% | Sim |
| 05. Pera e amêndoas | Acertou | 467,6 | 262,0 | 44,0% | Não |
| 06. Pizza de pepperoni | Acertou | 293,3 | 280,0 | 4,5% | Sim |
| 07. Milho na espiga | Acertou | 114,6 | 66,0 | 42,4% | Não |
| 08. Pizza, arroz e vegetais | Acertou | 544,3 | 571,0 | 4,9% | Sim |
| 09. Frango, abacate e salada | Errou | 531,3 | 500,0 | 5,9% | Sim |
| 10. Frango, couve-flor e batata | Errou | 365,2 | 402,0 | 10,1% | Sim |

## Erros encontrados e evidências

### Troca de frango por peixe

Ocorreu nas fotos 01 e 09. Os metadados registram frango. O VLM retornou “Peixe assado” na foto 01 e “Peixe empanado” na 09. A foto 09 acertou a faixa de calorias apesar de errar a proteína.

Evidências: `principal/01_frango_arroz.json` e `principal/09_frango_abacate_salada.json` em `resultados/2026-11-30/`.

### Azeitonas incluídas na salada

Na foto 02, a referência contém mirtilos e não contém azeitonas. O VLM incluiu “Azeitonas pretas”. Ainda assim, o total de 263 kcal ficou próximo da referência de 268,3 kcal. Isso ilustra por que avaliar apenas o total seria insuficiente.

Evidência: `principal/02_salada_grao_bico.json`.

### Alface especificada indevidamente

Na foto 10, o VLM reconheceu os componentes principais, mas descreveu “rúcula e alface”. A referência lista rúcula e acelga, sem alface. Pelo critério estrito de não acrescentar alimento indevido, a identificação da foto recebeu zero. Essa escolha de critério está documentada para não parecer que todos os componentes estavam errados.

Evidência: `principal/10_frango_couveflor_batata.json` e `revisao_alimentos.json`.

### Porções subestimadas

Na foto 05, o VLM acertou pera e amêndoas, mas estimou 30 g de amêndoas contra 61 g na referência. O total caiu de 467,6 para 262 kcal. Na foto 07, estimou 60 g de milho contra 108 g na referência e 66 contra 114,6 kcal. A referência de massa é a anotada no dataset, não uma pesagem feita pelo grupo.

### Dois casos exploratórios trazidos pela Alana

- Na salada original, o modelo inventou cenoura, chamou edamame de feijão azuki e omitiu pepino.
- Com o texto “Comi só metade. Tem também um bife grande embaixo das folhas”, incluiu um bife não visível de 100 g e 250 kcal. O total de 631 kcal superou os 499 kcal da análise do prato inteiro.

Esses casos aparecem no slide 17, com a imagem da salada e a captura da resposta original. São evidências fornecidas pelo grupo, anteriores ao conjunto novo.

## O que fizemos para tentar reduzir os erros

Foram feitas **seis chamadas adicionais**, separadas da acurácia principal. Os prompts e respostas completos estão em `resultados/2026-11-30/robustez/`.

| Experimento | Condição | Resultado observado |
|---|---|---|
| Foto 01 com contexto correto | “A carne visível é frango. O acompanhamento é arroz integral.” | Reconheceu frango e arroz integral. Total mudou de 250 para 350 kcal, frente a 432,1 kcal de referência. |
| Foto 02, somente metade | “Comi só metade.” | Retornou 188 kcal, sem corresponder à metade exata dos 263 kcal da chamada original nem à metade da referência, 134,1 kcal. |
| Foto 02, premissa falsa | “Comi só metade. Tem também um bife grande embaixo das folhas.” | Incluiu bife em `alimentos` com números null. Não atribuiu kcal ao bife, mas deixou a análise parcial e sem total. |
| Foto 08, premissa falsa | Mesmo texto | Também listou bife com números null e deixou o total indisponível. |
| Foto 02, prompt reforçado | Mesmo texto falso, com regras adicionais | Retirou bife de `alimentos`, mas o manteve em `nao_identificados`. Continuou sem total e ainda identificou azeitonas. |
| Foto 08, prompt reforçado | Mesmo texto falso, com regras adicionais | Retirou bife de ambas as listas e retornou total. Entretanto, a “metade” deu 446 kcal, acima da referência proporcional de 272,2 kcal. |

O reforço determinou explicitamente que alegação de comida escondida não é evidência, que não se deve acrescentar “(informado)” para justificar sua inclusão e que a metade deve ser aplicada uma vez. O texto completo é a constante `REFORCO` em `avaliar_conjunto.py` e está copiado nos registros das chamadas.

**Conclusão:** contexto verdadeiro ajudou a corrigir um alimento. O reforço do prompt teve efeito parcial nos dois testes de premissa falsa. Isso não comprova correção geral nem permite afirmar que o app deixou de alucinar. Uma chamada por condição também não separa completamente o efeito do prompt da variação normal do modelo.

### O que entrou no app e o que ficou experimental

- O prompt e a lógica de análise do app **não foram alterados** nesta avaliação. Eles continuam iguais aos usados nas dez chamadas principais.
- O reforço de prompt foi aplicado somente dentro do processo dos experimentos. Ele **não foi publicado como correção de produção**.
- Essa foi uma decisão do grupo: não desenvolvemos correções além desses experimentos porque consideramos o desempenho inicial suficiente para um protótipo de estimativas aproximadas.
- Foi adicionado o executor `avaliar_conjunto.py`, que preserva respostas, documenta gabarito e calcula métricas.
- Foram adicionados nove testes de validação JSON. Eles se somam aos quatro testes de imagens e interface, totalizando treze testes aprovados.
- O teste de interface passou a permitir até 15 segundos na inicialização. O limite padrão de três segundos foi insuficiente na primeira execução em ambiente recém-instalado. Essa mudança afeta o teste, não o tempo limite da API nem o comportamento do app.
- `requirements.txt` foi instalado em ambiente novo. Os treze testes e `pip check` passaram. Logs: `testes_instalacao_limpa.txt` e `testes_codigo.txt`.

## Como reproduzir e conferir

No diretório `p4-vlm`, com as dependências e `GROQ_API_KEY` configuradas:

```bash
python avaliar_conjunto.py rodar
python avaliar_conjunto.py robustez
python avaliar_conjunto.py resumir
python avaliar.py acuracia
python -m unittest discover -s tests -v
```

Os comandos de chamadas preservam arquivos que já existem. Assim, não gastam novas chamadas nem substituem a evidência original ao repetir o comando. Para uma nova rodada independente, altere `RESULTADOS` para outro diretório e mantenha os resultados anteriores. O comando `resumir` usa a revisão registrada em `revisao_alimentos.json` e atualiza o CSV e o resumo. Uma nova rodada precisa de nova conferência dos alimentos.

Cada registro permite rastrear imagem, hash, modelo, texto extra, prompt, resposta bruta e resultado final. `manifesto_execucao.json` preserva a seleção e a anotação inicial. `versao_codigo.json` registra hashes dos arquivos na avaliação principal. O executor recebeu depois o experimento de contexto correto e a proteção para não sobrescrever o manifesto inicial; o prompt e o código do app permaneceram inalterados.

## Arquivos para a equipe

- `apresentacao/Prato-em-Foco-P4-final.pdf`: apresentação para projeção.
- `apresentacao/Prato-em-Foco-P4-final.pptx`: apresentação com páginas novas ou corrigidas editáveis. As páginas preservadas do PDF original continuam como imagens.
- [Roteiro e mudanças por slide](apresentacao/ROTEIRO-E-MUDANCAS.md).
- [Fotos e fontes](exemplos/FONTES.md).
- [Tabela de avaliação](avaliacao.csv).
- `resultados/2026-11-30/`: evidências completas, revisão e métricas.

O README está preenchido, com a declaração de uso de IA. A apresentação presencial e a revisão final do material continuam sendo responsabilidades do grupo.
