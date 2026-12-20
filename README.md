# Predição de avaliações negativas na entrega de pedidos de e-commerce

Projeto de pesquisa desenvolvido por **Eduardo Fernando Alves Correia**, na Especialização em Ciência de Dados da Universidade Tecnológica Federal do Paraná (UTFPR).

O estudo investiga a capacidade de modelos supervisionados de classificação binária de antecipar avaliações negativas de pedidos no instante da entrega efetiva ao consumidor, utilizando informações individuais dos pedidos e históricos operacionais e reputacionais dos agentes do marketplace.

## Problema de pesquisa

- Qual é a capacidade preditiva dos atributos individuais dos pedidos?
- Qual é a capacidade preditiva dos atributos históricos quando utilizados isoladamente?
- Em que medida a incorporação dos históricos melhora o desempenho dos modelos baseados nos atributos individuais?

A variável-alvo é a ocorrência de uma avaliação negativa (notas 1 ou 2; classe 1). Avaliações de 3 a 5 estrelas correspondem à classe 0. Os resultados são condicionais à população elegível definida retrospectivamente, composta por pedidos entregues com avaliações de classe concordante e primeira resposta posterior à entrega.

## Dados e metodologia

A fonte é o [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).

Dos 99.441 pedidos originais, 91.001 atenderam aos critérios de elegibilidade. O particionamento cronológico e o controle da disponibilidade dos rótulos resultaram em 89.506 pedidos utilizados nas partições experimentais.

| Partição | Pedidos |
|---|---:|
| Treinamento | 63.277 |
| Validação | 12.484 |
| Teste | 13.745 |

Foram realizadas 30 configurações experimentais principais, incluindo modelos de referência, regressão logística, Random Forest, HistGradientBoosting, XGBoost, estratégias de balanceamento, otimização e ensembles. Na ampliação histórica, foram comparadas quatro famílias de atributos:

| Família | Informações | Atributos brutos |
|---|---|---:|
| A | Individuais | 108 |
| B | Históricos principais | 502 |
| C | Individuais e históricos principais | 610 |
| C+ | C e histórico vendedor × produto | 664 |

Os históricos consideram somente eventos disponíveis antes da entrega-alvo, com exclusão do próprio pedido. O protocolo reserva o teste para a avaliação final e congela modelos, pré-processamento, calibradores e limiares antes de sua abertura.

## Principais resultados

A Average Precision (AP) é a métrica principal.

| Experimento | Família | AP no teste |
|---|---|---:|
| E001 — Dummy | — | 0,0822 |
| E020 — XGBoost | A | 0,1885 |
| E023 — XGBoost | B | 0,1583 |
| E026 — XGBoost | C | 0,2039 |
| E030 — XGBoost | C+ | 0,2004 |

A família C apresentou ganho relativo de **8,18%** na AP em relação à família A (IC 95%: 2,25% a 13,78%). A inclusão complementar da relação vendedor × produto não demonstrou ganho incremental conclusivo sobre C no teste.

![Ganhos relativos da AP no teste e respectivos intervalos de confiança de 95%](outputs/figuras/ganhos_relativos_ap.png)

O E030 foi selecionado pela AP de validação e permaneceu como candidato principal, ainda que o E026 tenha apresentado a maior AP observada no teste. Na priorização retrospectiva de 5% dos pedidos de teste, o E030 alcançou precisão de 30,09% e lift de 3,66.

O estudo evidencia contribuição preditiva dos históricos e potencial para triagem de pedidos. Não estima efeitos causais, retorno econômico ou eficácia de intervenções. A generalização para outros marketplaces e períodos requer investigação adicional.

## Organização do repositório

| Caminho | Conteúdo |
|---|---|
| [notebooks/](notebooks/) | Auditoria, engenharia de atributos, experimentação e avaliação final |
| [docs/](docs/) | Especificações, decisões metodológicas, dicionários de atributos e protocolo de reprodução |
| [scripts/download_data.py](scripts/download_data.py) | Obtenção da base original |
| [data/](data/) | Orientações de obtenção dos dados e diretórios locais de processamento |
| [outputs/resultados/](outputs/resultados/) | Métricas consolidadas e resultados da avaliação |
| [outputs/figuras/](outputs/figuras/) | Figura de ganhos relativos de AP |
| [artigo/artigo.pdf](artigo/artigo.pdf) | Artigo científico |
| [requirements.txt](requirements.txt) | Dependências principais |
| [requirements-lock.txt](requirements-lock.txt) | Versões do ambiente experimental |

## Reprodução

Há duas possibilidades:

1. **Consulta e reprodução dos resultados consolidados:** examinar os outputs dos notebooks e os arquivos em `outputs/resultados/`, incluindo métricas, intervalos de confiança e ganhos relativos. A figura pode ser regenerada pela subseção 8.5 do notebook 06 sem repetir os treinamentos.
2. **Reprodução experimental integral:** configurar o ambiente, obter a base original e executar os seis notebooks em ordem, gerando localmente os dados intermediários e checkpoints.

A instalação de referência utiliza Python 3.12.3:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip check
python scripts/download_data.py
```

O arquivo congelado corresponde ao ambiente Linux do estudo; a compatibilidade em outras plataformas não foi validada. Para detalhes de execução, verificações e limitações, consulte **[Reprodutibilidade](docs/reprodutibilidade.md)** e **[Dados](data/README.md)**.

## Apresentação do estudo

- [Apresentação em HTML](apresentacao/apresentacao_olist.html)
- [Vídeo da apresentação](URL_DO_VIDEO)

## Créditos e uso dos dados

Autor: Eduardo Fernando Alves Correia — UTFPR.

Os dados originais são disponibilizados publicamente pelo Olist no Kaggle. O repositório não redistribui os CSVs originais, bases processadas, checkpoints nem previsões individualizadas por pedido. Consulte a licença e as condições de uso na página oficial do dataset.

As referências bibliográficas estão reunidas no artigo científico.
