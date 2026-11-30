# Prato em Foco

Uma foto do prato, uma estimativa do que você está comendo.

## Sobre o projeto

O Prato em Foco surgiu da nossa vontade de facilitar o acompanhamento da alimentação no dia a dia. Percebemos que registrar manualmente tudo o que comemos pode ser trabalhoso, principalmente quando precisamos anotar os alimentos, as quantidades e as calorias de cada refeição. Por isso, pensamos em uma aplicação que utiliza a visão computacional para ajudar nesse processo a partir de uma foto do prato.

Com o aplicativo, a pessoa pode enviar uma foto ou utilizar a câmera para receber uma estimativa dos alimentos presentes na refeição, das porções e das calorias. Também é possível acrescentar informações sobre o prato, como o tipo de preparo ou a quantidade consumida. Nosso objetivo é oferecer uma maneira simples de visualizar essas informações, deixando claro que os resultados são estimativas e podem conter erros, já que uma imagem não permite determinar com precisão o peso e todos os ingredientes de uma refeição.

**Proposta em uma frase:** para quem quer acompanhar o que come no dia a dia, o app recebe uma foto do prato e devolve os alimentos identificados, as porções e as calorias estimadas.

[Abrir o app](https://prato-em-foco-p4.streamlit.app).

## Como funciona

Você envia uma foto ou usa a câmera, acrescenta uma informação se quiser e clica em Analisar prato. Pode informar, por exemplo, que o arroz é integral ou que comeu só metade.

O app prepara a imagem e envia a foto junto com o texto para o modelo pela API da Groq. A resposta aparece em uma tabela, com o total estimado em destaque, o nível de confiança e uma observação sobre as incertezas da análise.

Em Ver detalhes, dá para consultar e baixar a resposta em JSON. O histórico guarda as últimas dez análises enquanto a sessão estiver aberta.

Os valores são aproximados. A foto não mostra o peso exato nem tudo que entrou no preparo, então o resultado não substitui uma avaliação nutricional.

## Por que usamos um VLM

Escolhemos utilizar um modelo de linguagem com visão (VLM) porque a aplicação precisa interpretar mais do que os elementos que aparecem em uma imagem. Além de reconhecer os alimentos, o modelo deve considerar informações escritas pelo usuário, como o tipo de preparo ou a quantidade que foi consumida. Dessa forma, conseguimos trabalhar com a foto e com o contexto textual em uma mesma análise.

Um detector de objetos, como o YOLO, pode localizar objetos pertencentes às classes para as quais foi treinado. Já modelos como o CLIP permitem comparar imagens com descrições. Para a proposta do Prato em Foco, consideramos mais adequado utilizar um VLM porque ele permite combinar a imagem com as informações fornecidas pelo usuário e produzir uma resposta organizada em formato estruturado.

Durante os testes, percebemos que essa escolha também apresenta limitações. O modelo pode confundir alimentos visualmente parecidos, mencionar ingredientes que não aparecem na imagem e estimar incorretamente as porções e calorias. Por isso, além de desenvolver a aplicação, avaliamos seus resultados e registramos os erros encontrados, entendendo que as respostas não devem ser consideradas medidas nutricionais exatas.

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

A avaliação principal usou dez fotos reais do Nutrition5k. Esse conjunto traz imagens de refeições, ingredientes, massas e valores nutricionais de referência. A seleção das dez fotos de teste e a preparação do gabarito inicial foram realizadas com auxílio do Codex. Depois, um integrante do grupo (Henrique) conferiu à mão, foto a foto, o julgamento de acerto dos alimentos registrado em [revisao_alimentos.json](resultados/2026-11-30/revisao_alimentos.json). Não houve validação por nutricionista.

Cada imagem foi analisada uma vez, sem texto extra e sem fornecer o gabarito ao modelo. Para os alimentos, contamos como acerto quando os principais itens visíveis foram reconhecidos sem trocas ou inclusões indevidas. Para as calorias, aceitamos uma diferença de até 30 por cento em relação à referência.

O modelo acertou a identificação em 6 das 10 fotos, ou 60 por cento. Nas calorias, ficou dentro da margem em 7 das 10 fotos, ou 70 por cento. O erro absoluto médio foi de 64,1 kcal.

Esses resultados valem para essa amostra. Acertar a soma ou chegar perto das calorias de referência não significa que todos os alimentos foram reconhecidos corretamente.

A [tabela de avaliação](avaliacao.csv) e a [documentação completa](DOCUMENTACAO-AVALIACAO.md) mostram os resultados, os critérios e o processo de conferência de cada caso. A [lista de fontes das fotos](exemplos/FONTES.md) registra os links originais, os créditos e a licença CC BY 4.0 do Nutrition5k.

## Erros e tentativas de melhoria

Em dois pratos, o modelo chamou frango de peixe. Em uma salada, incluiu azeitonas que não constavam da referência, que trazia mirtilos. Também acertou os nomes da pera e das amêndoas, mas subestimou as porções e as calorias.

Nos testes anteriores trazidos pela Alana, o modelo inventou cenoura na salada, confundiu edamame com feijão azuki e deixou de reconhecer pepino. Em outro teste, aceitou a informação de que havia um bife escondido e incluiu 100 g de carne que não apareciam na foto. A análise de metade do prato chegou a 631 kcal, acima das 499 kcal da análise do prato inteiro.

Para verificar se esses problemas poderiam ser reduzidos, foram feitos, com apoio do Codex, dois experimentos: contexto correto e um reforço no prompt. Ao informar que a carne visível era frango e o acompanhamento era arroz integral, o modelo reconheceu os dois alimentos. O reforço contra comida escondida retirou o bife da lista de alimentos nos dois casos testados, mas ainda houve falhas no total e no ajuste da metade.

A melhora foi parcial. Foram seis chamadas extras, separadas da avaliação principal.

O grupo não desenvolveu correções além desses experimentos e decidiu não alterar o app publicado. Ao nosso ver, o desempenho inicial já é suficiente para um protótipo que entrega estimativas aproximadas e avisa das próprias incertezas. O reforço ficou restrito ao experimento, e os erros observados estão registrados nas limitações. As [respostas dos experimentos](resultados/2026-11-30/robustez/) estão salvas para a equipe conferir.

## Limitações

A foto não revela o peso exato, a profundidade da porção ou ingredientes escondidos. Óleo, molho e forma de preparo podem mudar bastante as calorias. O modelo também pode dar respostas diferentes para a mesma imagem.

Cada análise consome cerca de 2,7 mil tokens de entrada (2.708 nas chamadas da avaliação), e o plano gratuito da Groq limita as chamadas por minuto. Em análises seguidas, o app pode pedir para esperar um pouco.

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

A ideia do Prato em Foco e a proposta de desenvolver uma aplicação para analisar fotos de refeições partiram do grupo. As ferramentas de inteligência artificial foram utilizadas como apoio para transformar essa ideia em uma aplicação funcional, auxiliar no planejamento, produzir partes do código, estruturar os testes, elaborar a documentação e revisar a apresentação. Durante o desenvolvimento, utilizamos as ferramentas de forma iterativa: apresentávamos o objetivo, analisávamos as explicações e sugestões recebidas e tomávamos decisões sobre os próximos passos. O grupo acompanhou o processo e revisou os materiais utilizados no projeto.

O README foi redigido com auxílio de IA a partir das ideias, informações e decisões fornecidas pelo grupo e posteriormente revisado pelos integrantes. A proposta também foi inicialmente redigida com auxílio de IA e revisada pelo grupo. Os integrantes respondem pelo conteúdo final e pelas decisões e justificativas apresentadas.

A apresentação de slides foi gerada com IA e depois adaptada e corrigida a partir de prompts do grupo. Esses prompts não foram salvos.

### Claude Code (Anthropic)

- **Implementação inicial:** gerou a estrutura inicial do aplicativo a partir do `perguntar_vlm` da Aula 09, incluindo `vlm_client.py`, `app.py` e `avaliar.py`.
- **Ajustes e desenvolvimento:** apoiou alterações no prompt, na validação e na interface, incluindo trabalho em `prompts.py`, `analise.py`, `app.py` e `vlm_client.py`.
- **Planejamento e revisão:** ajudou a dividir o trabalho em etapas, registradas em [TAREFAS.md](TAREFAS.md), e apoiou revisões do código e do andamento do projeto.
- **Revisão humana:** o grupo revisou e testou o código antes de utilizá-lo.

### Codex (OpenAI)

- **Seleção das imagens e gabarito:** selecionou as dez fotos de teste do Nutrition5k, preparou o gabarito inicial e propôs o julgamento de acerto dos alimentos em cada foto. Esse julgamento foi depois conferido à mão por um integrante do grupo.
- **Script de avaliação:** gerou `avaliar_conjunto.py`, responsável por executar a avaliação do conjunto de fotos e os experimentos.
- **Testes automatizados:** gerou os testes localizados na pasta `tests/`, utilizados para verificar partes do código, incluindo a validação do JSON e o tratamento de imagens e interface.
- **Documentação da avaliação:** gerou `DOCUMENTACAO-AVALIACAO.md`, com os critérios, resultados e instruções para reproduzir e conferir a avaliação.
- **Fontes das imagens:** gerou `exemplos/FONTES.md`, reunindo as fontes, os créditos e as informações de licença das imagens utilizadas.
- **Roteiro da apresentação:** gerou `apresentacao/ROTEIRO-E-MUDANCAS.md`, com o roteiro, as alterações realizadas e a divisão das falas.
- **Revisão dos slides:** revisou a apresentação e refez os slides 6, 8, 9, 10, 12, 15, 16, 18, 19 e 20, conforme registrado no roteiro.

### Prompts usados com o Claude Code

Os prompts estão na ordem em que foram enviados, como foram escritos. Foram retirados apenas os e-mails e um pedido sobre o acesso ao repositório.

**24/11/2026**

1. Texto do grupo descrevendo o projeto, seguido de: “Vamos começar o trabalho e planejamento: coloquei a minha chave do groq já no .env.example já esta com o repositorio conectado”. A chave foi movida para o `.env` e nunca entrou no repositório.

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

2. “nomes: Thiago Alves Macena ([e-mail omitido]) Henrique Bouwman ([e-mail omitido]) (Alana Cavalcanti [e-mail omitido]) github henrique: https://github.com/henriquebouwman entregue um plano do que precisamos entregar e fazer por partes”
3. “parte 0 ate 3 esta feita já, avalie para ver se esta bom e se falta algo. não precisa ficar muito complexo”

**25/11/2026**

4. “percebi que ao analisar um prato ele ta errando um pouco as gramas para mais, teria como calibrar ou treinar isso?”

**30/11/2026**

5. “subi o slide, mas precisamos finalizar o readme, com a declaracao de IA e reveja se esta tudo certo como o professor pediu”

### Prompts usados com o Codex

Os prompts enviados ao Codex não foram preservados, por isso não estão listados aqui. As atividades realizadas com ele estão descritas na seção Codex acima.

## Integrantes

Thiago Alves Macena, Henrique Bouwman e Alana Cavalcanti.
