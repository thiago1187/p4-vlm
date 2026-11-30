# Fontes das dez fotografias de avaliação

As fotografias foram baixadas do **Nutrition5k**, conjunto público de fotografias reais de refeições de cafeterias. Os arquivos em `exemplos/` são os PNGs originais, sem edição. O app apenas aplica seu pré-processamento normal ao analisá-los.

- Autoria/crédito: Quin Thames, Arjun Karpur, Wade Norris, Fangting Xia, Liviu Panait, Tobias Weyand e Jack Sim. Google Research. **Nutrition5k**, CVPR 2021.
- [Repositório e documentação oficial](https://github.com/google-research-datasets/Nutrition5k).
- [Artigo original](https://arxiv.org/abs/2103.03375).
- Licença informada pelos autores: [Creative Commons Attribution 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Manter este crédito ao redistribuir imagens ou slides.
- Acesso e avaliação: **30/11/2026**, horário de Recife.
- Seleção: dez pratos diferentes, todos no arquivo oficial `rgb_test_ids.txt`. Escolha intencional por variedade, feita antes das respostas do modelo.

| Foto local | Identificador original | Kcal de referência | Foto na fonte oficial | Metadados |
|---|---|---:|---|---|
| [01_frango_arroz.png](01_frango_arroz.png) | `dish_1561663580` | 432.06 | [PNG original](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/imagery/realsense_overhead/dish_1561663580/rgb.png) | [CSV oficial](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/metadata/dish_metadata_cafe1.csv) |
| [02_salada_grao_bico.png](02_salada_grao_bico.png) | `dish_1564689138` | 268.27 | [PNG original](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/imagery/realsense_overhead/dish_1564689138/rgb.png) | [CSV oficial](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/metadata/dish_metadata_cafe1.csv) |
| [03_peixe_vagem_salada.png](03_peixe_vagem_salada.png) | `dish_1565898193` | 291.91 | [PNG original](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/imagery/realsense_overhead/dish_1565898193/rgb.png) | [CSV oficial](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/metadata/dish_metadata_cafe1.csv) |
| [04_ovos_bacon_brocolis.png](04_ovos_bacon_brocolis.png) | `dish_1561393764` | 280.80 | [PNG original](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/imagery/realsense_overhead/dish_1561393764/rgb.png) | [CSV oficial](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/metadata/dish_metadata_cafe1.csv) |
| [05_pera_amendoas.png](05_pera_amendoas.png) | `dish_1559849466` | 467.61 | [PNG original](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/imagery/realsense_overhead/dish_1559849466/rgb.png) | [CSV oficial](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/metadata/dish_metadata_cafe1.csv) |
| [06_pizza_pepperoni.png](06_pizza_pepperoni.png) | `dish_1560203400` | 293.28 | [PNG original](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/imagery/realsense_overhead/dish_1560203400/rgb.png) | [CSV oficial](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/metadata/dish_metadata_cafe1.csv) |
| [07_milho_espiga.png](07_milho_espiga.png) | `dish_1562788506` | 114.59 | [PNG original](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/imagery/realsense_overhead/dish_1562788506/rgb.png) | [CSV oficial](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/metadata/dish_metadata_cafe1.csv) |
| [08_pizza_arroz_vegetais.png](08_pizza_arroz_vegetais.png) | `dish_1563909580` | 544.31 | [PNG original](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/imagery/realsense_overhead/dish_1563909580/rgb.png) | [CSV oficial](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/metadata/dish_metadata_cafe1.csv) |
| [09_frango_abacate_salada.png](09_frango_abacate_salada.png) | `dish_1566587182` | 531.26 | [PNG original](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/imagery/realsense_overhead/dish_1566587182/rgb.png) | [CSV oficial](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/metadata/dish_metadata_cafe1.csv) |
| [10_frango_couveflor_batata.png](10_frango_couveflor_batata.png) | `dish_1563996509` | 365.18 | [PNG original](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/imagery/realsense_overhead/dish_1563996509/rgb.png) | [CSV oficial](https://storage.googleapis.com/nutrition5k_dataset/nutrition5k_dataset/metadata/dish_metadata_cafe1.csv) |

## Como conferir a referência

Em `referencias/conjunto.json`, cada foto tem URL de origem, SHA-256, título, lista de alimentos esperados e ingredientes com suas massas e kcal. `referencias/metadados_originais.csv` preserva as dez linhas originais dos CSVs oficiais. O identificador `dish_id` permite localizar cada linha na fonte.

As kcal de referência são as anotações nutricionais do dataset, calculadas com massas dos ingredientes e dados nutricionais. Elas não são uma segunda resposta do VLM, nem uma estimativa visual nossa. Não foram enviadas ao modelo.

## Critérios de seleção e limitações

Incluímos prato simples, preparação composta, mistura de folhas, alimento com parte não comestível, fruta com oleaginosa e pratos com proteínas semelhantes visualmente. Excluímos antes da avaliação um candidato cujo PNG não existia (`dish_1550705477`) e outro em que os metadados descreviam apenas quinoa apesar de vegetais visíveis (`dish_1566414225`). Nenhuma das dez imagens finais foi descartada por resultado ruim.

O Nutrition5k foi coletado em cafeterias na Califórnia. Esta amostra não representa toda a culinária brasileira. O uso do split oficial de teste não comprova que o VLM nunca teve contato com essas fotos durante seu treinamento.

Os metadados também listam temperos e itens encobertos. Não exigimos que o modelo enxergue o que está escondido. A revisão da anotação do pepino no prato 03 está registrada em `referencias/conjunto.json` e na documentação da avaliação.

## Fotos dos slides originais

Os exemplos antigos da Alana e os pratos de 765 e 580 kcal vieram do PDF fornecido pelo grupo. A fonte externa original dessas imagens não foi informada. Eles permanecem identificados como testes exploratórios do grupo, separados das dez fotos Nutrition5k e da acurácia. Não atribuímos essas imagens ao Nutrition5k.
