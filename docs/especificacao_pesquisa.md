# Especificação da Pesquisa
**Projeto Integrador | Pós-graduação em Ciência de Dados**

**Versão:** 0.1  
**Data:** 07/12/2026  
**Status:** Escopo aprovado, pendente de validação dos dados.

## 1. Identificação

**Título provisório**

Predição de avaliações negativas em marketplaces a partir de atributos transacionais e logísticos: um estudo experimental com aprendizado de máquina.

**Área de aplicação:** Ciência de Dados aplicada a comércio eletrônico e experiência do consumidor.

**Base de dados:** Brazilian E-Commerce Public Dataset by Olist.

## 2. Contextualização do problema

A experiência do consumidor em marketplaces é influenciada por diferentes aspectos da jornada de compra, incluindo características da transação, condições de pagamento, produtos adquiridos e desempenho logístico.

Avaliações negativas podem representar experiências insatisfatórias e fornecer sinais relevantes para a identificação de pedidos que merecem atenção das equipes de atendimento e relacionamento.

Nesse contexto, técnicas de aprendizado de máquina podem ser utilizadas para investigar a capacidade preditiva de atributos estruturados relacionados às transações e às entregas.

## 3. Pergunta de pesquisa

**Pergunta principal:**

Em que medida atributos transacionais e logísticos de um pedido permitem identificar avaliações negativas de consumidores em um marketplace?

**Pergunta secundária:**

A inclusão de atributos logísticos proporciona ganhos de desempenho em relação à utilização exclusiva de atributos transacionais?

## 4. Objetivos

### 4.1 Objetivo geral

Desenvolver e avaliar modelos de aprendizado de máquina para classificar pedidos associados a avaliações negativas, utilizando variáveis estruturadas de compras, pagamentos e entregas.

### 4.2 Objetivos específicos

1. Integrar e preparar dados públicos de transações, pagamentos, produtos, entregas e avaliações.
2. Identificar atributos potencialmente relacionados às avaliações negativas.
3. Desenvolver modelos de classificação supervisionada.
4. Comparar o desempenho dos modelos utilizando atributos transacionais e conjuntos combinados com atributos logísticos.
5. Avaliar os resultados por meio de métricas apropriadas para classificação desbalanceada.
6. Discutir a aplicabilidade dos resultados no contexto de experiência do consumidor e relacionamento em e-commerce.

## 5. Base de dados

**Fonte:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Conjunto público de dados anonimizados de comércio eletrônico brasileiro disponibilizado pela Olist.

Tabelas inicialmente previstas:

- orders;
- order_items;
- order_payments;
- order_reviews;
- products;
- customers.

A inclusão de outras tabelas dependerá da necessidade experimental.

**Unidade de análise:** pedido.

**População experimental:** pedidos entregues que possuam avaliação registrada e válida.

A quantidade efetiva de registros e a distribuição das classes serão determinadas durante a auditoria dos dados.

## 6. Variável-alvo

Classificação binária baseada na nota registrada pelo consumidor.

| Nota | Classe |
|---|---|
| 1 ou 2 estrelas | Negativa (1) |
| 3, 4 ou 5 estrelas | Não negativa (0) |

A classificação será realizada no nível do pedido.

## 7. Conjuntos de atributos experimentais

### Experimento A: atributos transacionais

Variáveis inicialmente previstas:

- Valor total dos itens.
- Valor total do frete.
- Quantidade de itens.
- Quantidade de vendedores.
- Tipo de pagamento.
- Quantidade de parcelas.
- Categorias dos produtos.
- Estado de destino do consumidor.
- Variáveis temporais da compra.

### Experimento B: atributos transacionais e logísticos

Todos os atributos do Experimento A, acrescidos de:

- Tempo entre compra e entrega.
- Diferença entre data estimada e efetiva de entrega.
- Indicador de atraso na entrega.
- Tempo entre aprovação do pagamento e postagem, caso disponível e consistente.

A disponibilidade, qualidade e viabilidade de cada atributo serão verificadas durante a auditoria.

**Regra contra vazamento de dados:** não utilizar texto da avaliação, nota, título da avaliação, data de criação da avaliação ou qualquer informação produzida após o momento hipotético da previsão.

O momento de previsão será considerado após a entrega do pedido e antes da publicação da avaliação.

## 8. Modelos de aprendizado de máquina

Modelos previstos:

1. Regressão Logística.
2. Árvore de Decisão.
3. Random Forest.

**Baseline adicional:** Dummy Classifier.

Os modelos serão executados sobre os dois conjuntos de atributos, permitindo seis configurações principais de comparação.

Os parâmetros serão inicialmente definidos com configurações controladas. Ajustes adicionais dependerão dos resultados e do tempo disponível.

## 9. Protocolo experimental

- Divisão temporal dos dados.
- Treinamento: aproximadamente 70%.
- Validação: aproximadamente 15%.
- Teste: aproximadamente 15%.
- Pré-processamento ajustado exclusivamente com os dados de treinamento.
- Ajustes de hiperparâmetros realizados sem acesso ao conjunto de teste.
- Tratamento do desbalanceamento avaliado sem contaminar os conjuntos de validação e teste.

A ordenação temporal deverá considerar a data de entrega, pois esse é o momento hipotético da previsão.

A divisão definitiva e os limites cronológicos serão registrados após a auditoria.

## 10. Métricas de avaliação

Métricas previstas:

- Precision.
- Recall.
- F1-score.
- ROC-AUC.
- Average Precision.
- Matrizes de confusão.

A análise dará atenção especial à capacidade de identificação da classe negativa, evitando interpretar acurácia isoladamente como indicador de qualidade.

## 11. Contribuição esperada

Produzir uma avaliação experimental reproduzível da capacidade preditiva de atributos transacionais e logísticos na identificação de avaliações negativas em um marketplace brasileiro.

Investigar se a inclusão de informações logísticas proporciona ganhos de desempenho em comparação com atributos exclusivamente transacionais.

Os resultados poderão oferecer subsídios para discutir aplicações de modelos preditivos em processos de monitoramento da experiência do consumidor e direcionamento de ações de relacionamento.

## 12. Limitações previstas

- Utilização de um único marketplace.
- Dados históricos referentes ao período de 2016 a 2018.
- Disponibilidade de avaliações somente para pedidos avaliados.
- Possível desbalanceamento entre classes.
- Ausência de informações sobre todos os aspectos da experiência do consumidor.
- Resultados preditivos não demonstram relações causais.
- A identificação de avaliações negativas não equivale à predição direta de recompra ou retenção.

## 13. Itens fora do escopo

- Desenvolvimento de uma aplicação comercial.
- Implantação de modelos em produção.
- Integração com APIs de marketplaces.
- Modelos de linguagem e análise textual de avaliações.
- Redes neurais e arquiteturas multimodais.
- Predição direta de churn ou recompra.
- Investigação causal dos fatores associados à insatisfação.

## 14. Entregáveis

1. Base analítica processada e documentada.
2. Scripts e notebooks reproduzíveis.
3. Registro das execuções experimentais.
4. Comparação dos modelos e conjuntos de atributos.
5. Gráficos e tabelas dos resultados.
6. Artigo científico no template oficial.
7. Apresentação final e vídeo de aproximadamente 10 minutos.

## 15. Critério de conclusão do estudo piloto

O estudo será considerado concluído quando:

- A base analítica estiver validada.
- A variável-alvo estiver corretamente construída.
- Os modelos estiverem executados nos dois conjuntos de atributos.
- As métricas estiverem calculadas e verificadas.
- Os resultados forem reproduzíveis.
- As limitações e implicações dos resultados estiverem documentadas.

**Referência metodológica:** o protocolo poderá sofrer ajustes após a auditoria dos dados e a análise dos trabalhos relacionados, desde que as alterações sejam registradas e justificadas.
