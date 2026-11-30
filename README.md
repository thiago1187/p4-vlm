# Prato em Foco

Uma foto do prato, uma estimativa do que você está comendo.

O Prato em Foco é o nosso projeto da Prática 4 de Visão Computacional. A ideia é ajudar quem quer ter uma noção da própria alimentação sem precisar registrar cada alimento manualmente.

Para quem quer acompanhar o que come no dia a dia, o app recebe uma foto do prato e devolve os alimentos identificados, as porções e as calorias estimadas. Também dá para acrescentar um detalhe sobre o preparo ou a quantidade consumida.

[Abrir o app](https://prato-em-foco-p4.streamlit.app).

## Como funciona

Você envia uma foto ou usa a câmera, acrescenta uma informação se quiser e clica em Analisar prato. Pode informar, por exemplo, que o arroz é integral ou que comeu só metade.

O app prepara a imagem e envia a foto junto com o texto para o modelo pela API da Groq. A resposta aparece em uma tabela, com o total estimado em destaque, o nível de confiança e uma observação sobre as incertezas da análise.

Em Ver detalhes, dá para consultar e baixar a resposta em JSON. O histórico guarda as últimas dez análises enquanto a sessão estiver aberta.

Os valores são aproximados. A foto não mostra o peso exato nem tudo que entrou no preparo, então o resultado não substitui uma avaliação nutricional.

## Por que usamos um VLM

A nossa tarefa junta imagem e texto. O modelo precisa reconhecer o que aparece no prato e considerar informações como o tipo de alimento ou a quantidade consumida.

Um detector como o YOLO ajuda a localizar objetos das classes em que foi treinado. O CLIP ajuda a comparar uma imagem com descrições. Para este projeto, um VLM permite combinar a foto com o contexto da pessoa e devolver uma resposta estruturada, incluindo as incertezas.

Isso também traz um problema. O modelo pode confundir alimentos, inventar ingredientes ou estimar mal as porções. Por isso, os erros fazem parte da avaliação do projeto.

## Modelo e interface

Usamos o modelo `qwen/qwen3.8-27b` pela API da Groq, com temperature de 0,2. As imagens são reduzidas para até 1024 pixels no maior lado antes do envio. O processamento do modelo acontece na nuvem.

O prompt orienta o modelo a considerar apenas alimentos sustentados pela imagem, avisar quando não consegue identificar algo e tratar porções e calorias como estimativas. Também pede para não aceitar informações falsas sobre alimentos que não aparecem na foto. Essas regras ajudam a orientar a resposta, mas não garantem que o modelo vai segui-las.

A saída usa JSON com status, alimentos, porções, calorias, total, confiança, itens não identificados e observação. O código confere os campos e os números, recalcula a soma e deixa o total sem estimativa quando faltam informações. Essa validação confere a estrutura, mas não consegue garantir que o alimento foi reconhecido corretamente.

O [prompt completo](prompts.py) e uma [resposta real do teste com pizza](resultados/2026-11-30/principal/06_pizza_pepperoni.json) estão no repositório.

Escolhemos o Streamlit porque ele facilita montar a interface em Python. Os componentes de upload, câmera, tabela e mensagens já vêm prontos, o que ajudou a colocar o protótipo para funcionar e testar o fluxo inteiro.

## Como rodar no computador

Você precisa de Python e de uma chave da API da Groq. A instalação foi conferida com Python 3.14 em um ambiente novo.

Clone o repositório e entre na pasta do projeto.

```bash
git clone https://github.com/thiago1187/p4-vlm.git
cd p4-vlm
```

No macOS ou Linux, crie e ative um ambiente virtual.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

No Windows, usando o Prompt de Comando, faça assim.

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

Com o ambiente ativado, instale as dependências.

```bash
python -m pip install -r requirements.txt
```

Faça uma cópia de `.env.example` com o nome `.env`. Você pode copiar pelo gerenciador de arquivos. No macOS ou Linux, também pode usar o comando abaixo.

```bash
cp .env.example .env
```

Abra o arquivo `.env` e substitua o valor de `GROQ_API_KEY` pela sua chave. Mantenha o modelo indicado em `VISION_MODEL`. A chave pode ser criada no [console da Groq](https://console.groq.com).

O arquivo `.env` já está no `.gitignore`. Ele deve ficar somente no seu computador. No Streamlit publicado, a configuração pode ser feita pelo recurso de secrets.

Depois, inicie o app.

```bash
streamlit run app.py
```

Abra o endereço mostrado no terminal e envie uma foto. O app aceita JPG, PNG e WebP de até 10 MB. Se faltar a chave, ocorrer um erro de conexão ou a API atingir o limite de uso, a interface mostra uma mensagem.

## Avaliação e resultados

A avaliação principal usou dez fotos reais do Nutrition5k. Esse conjunto traz imagens de refeições, ingredientes, massas e valores nutricionais de referência. As fotos foram escolhidas por variedade antes das chamadas ao modelo.

Cada imagem foi analisada uma vez, sem texto extra e sem fornecer o gabarito ao modelo. Para os alimentos, contamos como acerto quando os principais itens visíveis foram reconhecidos sem trocas ou inclusões indevidas. Para as calorias, aceitamos uma diferença de até 30 por cento em relação à referência.

O modelo acertou a identificação em 6 das 10 fotos, ou 60 por cento. Nas calorias, ficou dentro da margem em 7 das 10 fotos, ou 70 por cento. O erro absoluto médio foi de 64,1 kcal.

Esses resultados valem para essa amostra. Acertar a soma ou chegar perto das calorias de referência não significa que todos os alimentos foram reconhecidos corretamente.

A [tabela de avaliação](avaliacao.csv) e a [documentação completa](DOCUMENTACAO-AVALIACAO.md) mostram os resultados, os critérios e o processo de conferência de cada caso. A [lista de fontes das fotos](exemplos/FONTES.md) registra os links originais, os créditos e a licença CC BY 4.0 do Nutrition5k.

## Erros e tentativas de melhoria

Em dois pratos, o modelo chamou frango de peixe. Em uma salada, incluiu azeitonas que não constavam da referência, que trazia mirtilos. Também acertou os nomes da pera e das amêndoas, mas subestimou as porções e as calorias.

Nos testes anteriores trazidos pela Alana, o modelo inventou cenoura na salada, confundiu edamame com feijão azuki e deixou de reconhecer pepino. Em outro teste, aceitou a informação de que havia um bife escondido e incluiu 100 g de carne que não apareciam na foto. A análise de metade do prato chegou a 631 kcal, acima das 499 kcal da análise do prato inteiro.

Para tentar reduzir esses problemas, testamos contexto correto e um reforço no prompt. Ao informar que a carne visível era frango e o acompanhamento era arroz integral, o modelo reconheceu os dois alimentos. O reforço contra comida escondida retirou o bife da lista de alimentos nos dois casos testados, mas ainda houve falhas no total e no ajuste da metade.

A melhora foi parcial. Foram seis chamadas extras, separadas da avaliação principal. O reforço ficou restrito ao experimento e não foi aplicado ao app publicado. As [respostas dos experimentos](resultados/2026-11-30/robustez/) estão salvas para a equipe conferir.

## Limitações

A foto não revela o peso exato, a profundidade da porção ou ingredientes escondidos. Óleo, molho e forma de preparo podem mudar bastante as calorias. O modelo também pode dar respostas diferentes para a mesma imagem.

Cada foto consome cerca de 2 mil tokens de entrada, e o plano gratuito da Groq limita as chamadas por minuto. Em análises seguidas, o app pode pedir para esperar um pouco.

A confiança exibida é uma avaliação do próprio modelo, não uma taxa de acerto medida. Além disso, as dez fotos vêm de um único conjunto de cafeterias na Califórnia e não representam toda a variedade de pratos do nosso dia a dia.

## Como conferir os testes

Para calcular a acurácia a partir da avaliação já preenchida, use este comando.

```bash
python avaliar.py acuracia
```

Para executar os testes do código, use o comando abaixo. São treze testes, nove de validação do JSON e quatro de leitura de imagens e interface. Todos passaram também em uma instalação nova. Eles verificam o código, não a acurácia do modelo.

```bash
python -m unittest discover -s tests -v
```

O arquivo `avaliar_conjunto.py` executa a avaliação das fotos e os experimentos. Ele preserva as respostas que já estão salvas. As instruções para uma nova rodada estão na [documentação da avaliação](DOCUMENTACAO-AVALIACAO.md#como-reproduzir-e-conferir).

## Apresentação e exemplos

A [apresentação em PDF](apresentacao/Prato-em-Foco-P4-final.pdf) reúne os prints do app, as fotos, os resultados e as limitações. Também há uma [versão em PowerPoint](apresentacao/Prato-em-Foco-P4-final.pptx) e um [roteiro com as mudanças e a divisão das falas](apresentacao/ROTEIRO-E-MUDANCAS.md).

As fotos para testar estão na pasta [exemplos](exemplos/). As respostas completas e os registros da avaliação estão em [resultados](resultados/2026-11-30/).

## Declaração de uso de IA

A disciplina permite o uso de IA no código e pede que a proposta e o README sejam autorais. Usamos IA nestas partes do projeto.

- **Código.** O Claude Code, da Anthropic, gerou a estrutura inicial do app a partir do `perguntar_vlm` da Aula 09: `vlm_client.py`, `app.py` e `avaliar.py`. Os ajustes seguintes no prompt, na validação e na interface (`prompts.py`, `analise.py`, `app.py` e `vlm_client.py`) também foram feitos com apoio de IA. Revisamos e testamos o código antes de usar.
- **Planejamento e revisão.** O Claude Code ajudou a dividir o trabalho em partes, no arquivo [TAREFAS.md](TAREFAS.md), e revisou o código e o andamento do projeto.
- **Conferência da avaliação.** A conferência visual das dez fotos e a comparação dos nomes com o gabarito tiveram apoio do Codex, da OpenAI. Os critérios e as justificativas de cada caso estão em [revisao_alimentos.json](resultados/2026-11-30/revisao_alimentos.json). Não houve revisão independente de um nutricionista.

A ideia, a proposta, este README, os slides e a escolha das fotos de teste são do grupo. As respostas em `resultados/` são saídas do próprio modelo avaliado, sem edição.

### Prompts usados com o Claude Code

Os prompts estão na ordem em que foram enviados, como foram escritos. Tiramos apenas os e-mails e um pedido sobre o acesso ao repositório.

**24/11/2026**

1. "preciso fazer a P4, analise oque eu preciso fazer para eu ja ir adiantando o trabalho. divida em tarefas meu grupo tem 3 pessoas. regra de trabalho comigo, utilize a minha conta github quando for fazer comandos git, a conta ja esta nesse macbook thiago1187 o nome. tambem nao utilize algo muito aprofundado por ser um trabalho tranquilo e com zero valor de comercial, é somente pratico e experimental"
2. "leitor de rotulo para quem tem alergia é legal, pode ser qualquer tema? pode usar o meu github a vontade, deixe publico, e nao deixe claude como colaborador, somente a minha conta real"
3. "declaracao de IA terá, mas por enquanto nao preencha nada, pois nao comecamos o trabalho estamos preparando"
4. "me de ideias legais e faceis de fazer"
5. "o tema pode ser quantas calorias tem o meu prato? ai tira foto do prato e descobre aproximadamente"
6. "como a ideia é de faculdade, pode ser reconhecer oque tem no prato e estimar as calorias, nao precisa ser perfeito"
7. "quero que voce crie um documento para mostrar a ideia do que vamos fazer, o tema e oque vamos inputar e ter de output. ferramentas que vamos utilizar e como vamos utilizar de forma simples de entender, isso é para eu mandar para outra ia entender do projeto ou ate os parceiros de grupo entender oque esta planejado"
8. "quero um doc, pdf sem mostrar a conta [omitida] e coisas que não importam"
9. Texto do grupo descrevendo o projeto, seguido de "Vamos começar o trabalho e planejamento: coloquei a minha chave do groq já no .env.example já esta com o repositorio conectado". A chave foi movida para o `.env` e nunca entrou no repositório.

   <details>
   <summary>Ver o texto do grupo</summary>

   > Quero sua ajuda para desenvolver a Prática 4 de Visão Computacional. Deixei disponíveis os materiais das aulas 09 e 10 e o arquivo "P4 — Sua Aplicação com VLM", que contém as orientações do professor. Leia esses arquivos para entender o que foi pedido e use o enunciado da P4 como referência principal. Aproveite os exemplos das aulas que fizerem sentido para o projeto.
   >
   > A ideia do nosso grupo é criar um aplicativo que analisa a foto de um prato de comida, identifica os alimentos e estima as calorias de cada um e do prato inteiro. Pensamos em algo simples: a pessoa envia uma foto ou usa a câmera, clica para analisar e recebe o resultado de forma organizada. Ela também pode acrescentar alguma informação, como "comi só metade" ou "o frango foi frito", para ajudar na análise.
   >
   > Sabemos que não dá para descobrir o peso e as calorias exatas só pela imagem. Por isso, o aplicativo precisa deixar claro que o resultado é aproximado e explicar quando não conseguir identificar um alimento ou estimar uma porção com segurança. Também não deve inventar ingredientes que não aparecem na foto.
   >
   > Pretendemos usar Python, Streamlit e um VLM pela API da Groq, aproveitando o que foi apresentado na Aula 09. Se houver código inicial disponível, veja o que já está feito antes de propor alterações. Queremos uma interface fácil de usar, com os alimentos, as porções estimadas e as calorias bem apresentados, mantendo a resposta em JSON disponível nos detalhes.
   >
   > Ajude a transformar essa ideia em um aplicativo funcionando, seguindo os requisitos de implementação, testes e apresentação que estão no enunciado. Queremos testar com fotos reais, registrar os acertos e os erros e entender as limitações do modelo. Não preencha resultados de testes que ainda não fizemos.
   >
   > Somos três integrantes e precisamos entender o código e as decisões para conseguir apresentar o trabalho. Explique as etapas de um jeito simples, relacionando com o conteúdo das aulas, e ajude a dividir as tarefas entre nós. Como a proposta e o README precisam ser autorais, nessas partes nos ajude a organizar as ideias e revisar o que escrevermos.
   >
   > Comece dizendo o que entendeu da ideia, se ela atende ao que o professor pediu e o que precisamos fazer primeiro. Depois, vamos desenvolvendo por etapas, mantendo o projeto dentro do que conseguimos implementar, testar e explicar.

   </details>

10. "nomes: Thiago Alves Macena ([e-mail omitido]) Henrique Bouwman ([e-mail omitido]) (Alana Cavalcanti [e-mail omitido]) github henrique: https://github.com/henriquebouwman entregue um plano do que precisamos entregar e fazer por partes"
11. "parte 0 ate 3 esta feita já, avalie para ver se esta bom e se falta algo. não precisa ficar muito complexo"

**25/11/2026**

12. "percebi que ao analisar um prato ele ta errando um pouco as gramas para mais, teria como calibrar ou treinar isso?"

**30/11/2026**

13. "subi o slide, mas precisamos finalizar o readme, com a declaracao de IA e reveja se esta tudo certo como o professor pediu"

## Integrantes

Thiago Alves Macena, Henrique Bouwman e Alana Cavalcanti.
