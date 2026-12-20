# Dicionário de atributos

## 1. Objetivo

Este documento apresenta as definições, origens, unidades de medida e regras de tratamento dos atributos construídos para a base analítica do estudo.

A unidade de análise é o pedido, identificado por `order_id`.

Os atributos preditores devem representar exclusivamente informações disponíveis no momento hipotético da previsão, definido como imediatamente após a entrega do pedido e antes da primeira resposta do consumidor à avaliação.

## 2. Identificação e variável-alvo

| Campo | Origem | Definição | Tipo |
|---|---|---|---|
| `order_id` | orders | Identificador único do pedido | Identificador |
| `avaliacao_negativa` | reviews | Indicador de avaliação negativa: notas 1 e 2 correspondem à classe 1; notas 3, 4 e 5 correspondem à classe 0 | Binário |

O identificador do pedido não será utilizado como atributo preditor.

A variável-alvo é consolidada conforme os critérios de elegibilidade e concordância de classes estabelecidos no documento de decisões metodológicas.

## 3. Atributos logísticos

Todos os atributos deste grupo são derivados da tabela `orders`.

| Atributo | Definição | Unidade | Tipo semântico |
|---|---|---|---|
| `tempo_aprovacao` | Intervalo entre a compra e a aprovação do pedido | Dias fracionários | Numérico contínuo |
| `tempo_preparacao` | Intervalo entre a aprovação e o encaminhamento à transportadora | Dias fracionários | Numérico contínuo |
| `tempo_transporte` | Intervalo entre o encaminhamento à transportadora e a entrega efetiva | Dias fracionários | Numérico contínuo |
| `tempo_entrega` | Intervalo entre a compra e a entrega efetiva | Dias fracionários | Numérico contínuo |
| `prazo_estimado` | Diferença entre a data estimada de entrega e a data da compra | Dias de calendário | Numérico discreto |
| `desvio_prazo` | Diferença entre a data efetiva e a data estimada de entrega | Dias de calendário | Numérico discreto |
| `entrega_atrasada` | Indicador de desvio de prazo estritamente positivo | 0 ou 1 | Binário |

### 3.1. Colunas de origem

| Atributo | Colunas utilizadas |
|---|---|
| `tempo_aprovacao` | `order_purchase_timestamp`, `order_approved_at` |
| `tempo_preparacao` | `order_approved_at`, `order_delivered_carrier_date` |
| `tempo_transporte` | `order_delivered_carrier_date`, `order_delivered_customer_date` |
| `tempo_entrega` | `order_purchase_timestamp`, `order_delivered_customer_date` |
| `prazo_estimado` | `order_purchase_timestamp`, `order_estimated_delivery_date` |
| `desvio_prazo` | `order_delivered_customer_date`, `order_estimated_delivery_date` |
| `entrega_atrasada` | Atributo derivado `desvio_prazo` |

### 3.2. Tratamento de inconsistências e valores ausentes

- Timestamps de aprovação anteriores à compra ou posteriores à entrega invalidam os atributos `tempo_aprovacao` e `tempo_preparacao`.
- Timestamps de postagem anteriores à compra ou posteriores à entrega invalidam os atributos `tempo_preparacao` e `tempo_transporte`.
- Postagens anteriores à aprovação invalidam o atributo `tempo_preparacao`.
- Entregas anteriores à compra invalidam os atributos `tempo_entrega` e `desvio_prazo`, além do indicador de atraso derivado.
- Datas estimadas anteriores à data da compra invalidam os atributos `prazo_estimado`, `desvio_prazo` e `entrega_atrasada`.
- A ausência de informações necessárias ao cálculo de um atributo é propagada como valor ausente.
- Valores ausentes não são imputados durante a engenharia de atributos.
- Valores extremos cronologicamente válidos são preservados nesta etapa.

### 3.3. Convenções temporais

Os intervalos de duração logística são calculados em dias fracionários, preservando a precisão dos timestamps.

Os atributos relacionados ao cumprimento do prazo prometido são calculados em dias de calendário, considerando que todas as datas estimadas de entrega da população experimental possuem horário registrado como meia-noite.

Um pedido entregue durante o dia prometido é considerado entregue no prazo, independentemente do horário da entrega.

O atributo `desvio_prazo` admite valores negativos, nulos ou positivos, representando entregas antecipadas, entregas na data prometida e entregas atrasadas, respectivamente.

O atributo `entrega_atrasada` assume valor 1 quando o desvio é positivo, valor 0 quando o desvio é menor ou igual a zero e valor ausente quando o desvio não está disponível.

### 3.4. Disponibilidade temporal

Os atributos logísticos são candidatos a preditores por representarem informações associadas à experiência de entrega e disponíveis, em princípio, no momento hipotético da previsão.

Eventos registrados após a entrega não são utilizados na construção dos atributos que dependem desses eventos.

A inclusão definitiva dos atributos nos experimentos será estabelecida durante a preparação e avaliação dos modelos.

## 4. Atributos comerciais

Todos os atributos deste grupo são derivados da tabela `items`, mediante agregação das informações na granularidade do pedido.

| Atributo | Definição | Unidade | Tipo semântico |
|---|---|---|---|
| `quantidade_itens` | Quantidade de registros de itens associados ao pedido | Contagem | Numérico discreto |
| `quantidade_produtos_distintos` | Quantidade de identificadores distintos de produtos associados ao pedido | Contagem | Numérico discreto |
| `quantidade_vendedores_distintos` | Quantidade de identificadores distintos de vendedores associados ao pedido | Contagem | Numérico discreto |
| `valor_produtos` | Soma dos preços individuais dos itens | R$ | Numérico monetário |
| `valor_frete` | Soma dos valores de frete dos itens | R$ | Numérico monetário |
| `valor_total_pedido` | Soma dos valores dos produtos e dos fretes | R$ | Numérico monetário |
| `valor_medio_item` | Média aritmética dos preços individuais dos itens | R$ | Numérico monetário |
| `valor_maximo_item` | Maior preço individual entre os itens do pedido | R$ | Numérico monetário |
| `proporcao_frete` | Razão entre o valor do frete e o valor total dos produtos e fretes | Proporção | Numérico contínuo |

### 4.1. Colunas de origem

| Atributo | Colunas utilizadas ou atributos de origem |
|---|---|
| `quantidade_itens` | `order_id`, `order_item_id` |
| `quantidade_produtos_distintos` | `product_id` |
| `quantidade_vendedores_distintos` | `seller_id` |
| `valor_produtos` | `price` |
| `valor_frete` | `freight_value` |
| `valor_total_pedido` | `valor_produtos`, `valor_frete` |
| `valor_medio_item` | `price` |
| `valor_maximo_item` | `price` |
| `proporcao_frete` | `valor_frete`, `valor_total_pedido` |

### 4.2. Granularidade e agregação

A tabela `items` apresenta um relacionamento de um para muitos com a tabela `orders`.

A chave composta por `order_id` e `order_item_id` foi validada quanto à unicidade e à ausência de valores ausentes.

A quantidade de itens é definida pela contagem dos registros associados ao pedido, e não pelo maior identificador sequencial.

As agregações são realizadas por `order_id`, preservando uma única observação por pedido.

A população experimental apresenta cobertura integral na tabela de itens, sendo composta por 104.008 registros de itens associados a 91.001 pedidos distintos.

### 4.3. Tratamento de inconsistências e valores ausentes

- Não foram identificados valores ausentes nas informações utilizadas para a construção dos atributos comerciais.
- Não foram identificados valores monetários negativos.
- Todos os preços individuais são estritamente positivos.
- Valores de frete iguais a zero são considerados admissíveis e preservados.
- Valores extremos admissíveis são preservados durante a engenharia de atributos.
- Não são realizados procedimentos de imputação, normalização ou transformação estatística nesta etapa.

### 4.4. Convenções monetárias

Os valores monetários são expressos em reais, preservando a precisão numérica dos cálculos.

O atributo `valor_total_pedido` representa exclusivamente a soma dos preços e fretes registrados na tabela `items`. Sua equivalência com os valores registrados na tabela `payments` não é pressuposta.

O atributo `proporcao_frete` representa a participação do frete no valor total dos produtos e fretes, sendo armazenado como proporção, e não como percentual.

### 4.5. Disponibilidade temporal

Os atributos comerciais representam informações relativas à composição e aos valores monetários do pedido, considerados disponíveis, em princípio, antes ou no momento hipotético da previsão.

Não são utilizadas informações provenientes das avaliações dos consumidores.

O campo `shipping_limit_date` não é utilizado na construção dos atributos.

A inclusão definitiva dos atributos comerciais nos experimentos será estabelecida durante a preparação e avaliação dos modelos.

## 5. Atributos de pagamento

Todos os atributos deste grupo são derivados da tabela `payments`, mediante agregação das informações na granularidade do pedido.

| Atributo | Definição | Unidade | Tipo semântico |
|---|---|---|---|
| `quantidade_pagamentos` | Quantidade de registros de pagamento com valor monetário estritamente positivo | Contagem | Numérico discreto |
| `quantidade_tipos_pagamento` | Quantidade de modalidades distintas com contribuição monetária positiva | Contagem | Numérico discreto |
| `maximo_parcelas` | Maior quantidade de parcelas registrada entre os pagamentos considerados, desde que todas as informações de parcelamento estejam disponíveis e sejam válidas | Contagem | Numérico discreto |
| `tipo_pagamento_principal` | Modalidade com maior valor monetário agregado no pedido | Categoria nominal | Categórico |
| `utilizou_cartao_credito` | Indicador de existência de pagamento por cartão de crédito com valor positivo | 0 ou 1 | Binário |
| `utilizou_boleto` | Indicador de existência de pagamento por boleto com valor positivo | 0 ou 1 | Binário |
| `utilizou_voucher` | Indicador de existência de pagamento por voucher com valor positivo | 0 ou 1 | Binário |
| `utilizou_cartao_debito` | Indicador de existência de pagamento por cartão de débito com valor positivo | 0 ou 1 | Binário |

### 5.1. Colunas de origem

| Atributo | Colunas utilizadas |
|---|---|
| `quantidade_pagamentos` | `order_id`, `payment_sequential`, `payment_value` |
| `quantidade_tipos_pagamento` | `payment_type`, `payment_value` |
| `maximo_parcelas` | `payment_installments`, `payment_value` |
| `tipo_pagamento_principal` | `payment_type`, `payment_value` |
| `utilizou_cartao_credito` | `payment_type`, `payment_value` |
| `utilizou_boleto` | `payment_type`, `payment_value` |
| `utilizou_voucher` | `payment_type`, `payment_value` |
| `utilizou_cartao_debito` | `payment_type`, `payment_value` |

### 5.2. Granularidade e agregação

A tabela `payments` apresenta um relacionamento de um para muitos com a tabela `orders`.

A população experimental apresenta cobertura integral na tabela de pagamentos, sendo inicialmente representada por 95.039 registros associados a 91.001 pedidos distintos.

A chave composta por `order_id` e `payment_sequential` foi validada quanto à unicidade e à ausência de valores ausentes.

Foram identificados 71 pedidos cujos identificadores sequenciais se iniciam em 2. Esses registros foram preservados, considerando a ausência de duplicidades e a correspondência monetária com os valores comerciais, admitindo-se uma diferença máxima de um centavo nos pedidos afetados.

A quantidade de pagamentos é definida pela contagem dos registros com contribuição monetária positiva, e não pelo maior identificador sequencial.

### 5.3. Tratamento de inconsistências e valores ausentes

Foram identificados dois registros de cartão de crédito com quantidade de parcelas igual a zero. Esses valores foram considerados inválidos exclusivamente para a construção do atributo de parcelamento.

Os pedidos e as demais informações dos respectivos pagamentos foram preservados.

Quando algum registro de pagamento considerado apresenta parcelamento inválido ou ausente, o atributo `maximo_parcelas` do pedido é considerado ausente.

Foram identificados quatro registros de voucher com valor monetário igual a zero. Todos pertencem a pedidos que apresentam outros registros de voucher com valores positivos.

Esses quatro registros foram preservados nos dados originais e na auditoria, mas não foram considerados na construção dos atributos preditores.

Após esse tratamento, 95.035 registros de pagamento são utilizados na engenharia de atributos, mantendo-se os 91.001 pedidos da população experimental.

Valores extremos admissíveis e parcelamentos positivos são preservados.

Não são realizados procedimentos de imputação nesta etapa.

### 5.4. Modalidade principal e indicadores binários

A modalidade principal é definida pela maior contribuição monetária agregada por modalidade dentro do pedido.

Os valores agregados são convertidos em centavos para a identificação da modalidade principal, evitando diferenças decorrentes da representação de números em ponto flutuante.

Não foram identificados empates na modalidade principal da população experimental.

Os indicadores binários representam a existência de contribuição monetária positiva de cada modalidade.

A quantidade de modalidades distintas corresponde à soma dos quatro indicadores binários.

### 5.5. Informações utilizadas exclusivamente para auditoria

O valor total dos pagamentos e as diferenças entre os valores comerciais e os valores de pagamento não são utilizados como atributos preditores.

Essa decisão considera a elevada correspondência monetária entre as tabelas `items` e `payments`, a redundância entre as representações monetárias e a impossibilidade de determinar a origem e a disponibilidade temporal das divergências observadas.

### 5.6. Disponibilidade temporal

A tabela `payments` não apresenta timestamps específicos dos registros de pagamento.

A utilização dos atributos deste grupo pressupõe que as informações representam condições de pagamento estabelecidas durante a transação comercial e disponíveis no momento hipotético da previsão.

Essa disponibilidade não pode ser diretamente verificada com os dados existentes.

A ausência de timestamps constitui uma limitação metodológica do estudo.

A inclusão definitiva dos atributos de pagamento nos experimentos será estabelecida durante a preparação e avaliação dos modelos.

## 6. Atributos históricos

### 6.1. Definição temporal

Os atributos históricos representam informações operacionais e reputacionais dos agentes do marketplace disponíveis antes do instante de predição, definido pela entrega efetiva do pedido analisado.

O próprio pedido é excluído de seu histórico.

São consideradas três abrangências temporais:

- `acum`: histórico acumulado anterior à predição.
- `30d`: histórico dos últimos 30 dias.
- `90d`: histórico dos últimos 90 dias.

As janelas possuem limite inferior inclusivo e limite superior exclusivo.

### 6.2. Grupos históricos

| Grupo | Atributos brutos | Retidos |
|---|---:|---:|
| Vendedores — operacional | 85 | 66 |
| Vendedores — reputacional | 58 | 58 |
| Produtos | 62 | 48 |
| Categorias | 108 | 95 |
| Vendedor × categoria | 108 | 94 |
| Rotas logísticas | 108 | 94 |
| Marketplace | 55 | 47 |
| Vendedor × produto | 68 | 54 |
| Total | 652 | 556 |

O grupo vendedor × produto possui caráter experimental complementar.

### 6.3. Atributos operacionais

| Componente do atributo | Definição |
|---|---|
| `n_compra` | Quantidade de pedidos anteriormente comprados. |
| `n_entrega` | Quantidade de pedidos anteriormente entregues. |
| `n_atrasada` | Quantidade de observações válidas para avaliação de atraso. |
| `media_atrasada` | Proporção de entregas realizadas após a data estimada. |
| `taxa_atraso_suav` | Taxa de atraso suavizada pela referência global temporal. |
| `n_duracao` | Quantidade de observações válidas de duração da entrega. |
| `media_duracao` | Duração média entre compra e entrega, em dias. |
| `dp_duracao` | Desvio-padrão populacional da duração das entregas. |
| `media_atraso_positivo` | Média do desvio positivo do prazo, atribuindo zero às entregas antecipadas ou pontuais. |
| `dp_atraso_positivo` | Desvio-padrão populacional do desvio positivo do prazo. |
| `media_preparacao` | Tempo médio entre aprovação e entrega à transportadora, em dias. |
| `dp_preparacao` | Desvio-padrão populacional do tempo de preparação. |

As contagens associadas às métricas representam o número de observações válidas utilizadas em seus cálculos.

### 6.4. Atributos reputacionais

| Componente do atributo | Definição |
|---|---|
| `n_concordantes` | Quantidade de pedidos históricos com avaliações concordantes quanto à classe. |
| `n_conflitos` | Quantidade de pedidos históricos com avaliações conflitantes quanto à classe. |
| `n_avaliados` | Soma dos pedidos concordantes e conflitantes. |
| `taxa_negativa` | Proporção de pedidos negativos entre os pedidos concordantes. |
| `taxa_negativa_suav` | Taxa negativa suavizada pela referência global temporal. |
| `taxa_conflito` | Proporção de pedidos conflitantes entre os pedidos avaliados. |
| `media_nota` | Média das notas médias dos pedidos concordantes. |
| `dp_nota` | Desvio-padrão populacional das notas médias dos pedidos concordantes. |
| `taxa_nota1` | Média das proporções de avaliações com nota 1 por pedido concordante. |
| `delta_taxa_negativa` | Diferença entre a taxa negativa suavizada recente e a acumulada. |

A classificação histórica de cada pedido é atualizada dinamicamente conforme novas respostas se tornam disponíveis.

As janelas reputacionais são determinadas pelo instante da última resposta conhecida antes da predição.

Pedidos com avaliações conflitantes são contabilizados separadamente e excluídos das estatísticas de negatividade e notas.

### 6.5. Suavização estatística

As taxas históricas suavizadas são calculadas por:

taxa_suavizada = (k + m × p_global) / (n + m)

Em que:

- k: quantidade de ocorrências do evento analisado.
- n: quantidade de observações históricas válidas.
- p_global: taxa global disponível no instante de predição, considerando a mesma abrangência temporal.
- m: intensidade de suavização, definida provisoriamente como 20.

A suavização reduz a instabilidade das estimativas associadas a agentes com poucas observações.

### 6.6. Agregação de múltiplos agentes

Pedidos podem possuir múltiplos vendedores, produtos, categorias, relações comerciais ou rotas.

As estatísticas são inicialmente calculadas por agente e posteriormente agregadas no nível do pedido.

| Sufixo | Significado |
|---|---|
| `mean` | Média entre os agentes conhecidos com estatística disponível. |
| `min` | Menor valor disponível entre os agentes conhecidos. |
| `max` | Maior valor disponível entre os agentes conhecidos. |

As agregações são realizadas sem ponderação pela quantidade de unidades ou pelo valor monetário dos agentes.

### 6.7. Identificadores e ausências

A ausência de histórico não implica desempenho negativo.

Contagens de eventos inexistentes são representadas por zero. Estatísticas sem observações válidas são representadas por valores ausentes, exceto quando a suavização permite obter uma estimativa válida.

Indicadores de identificadores desconhecidos distinguem problemas de identificação dos agentes da inexistência de experiência histórica.

### 6.8. Fontes e limitações

Os atributos históricos utilizam informações das tabelas de pedidos, itens, produtos, vendedores, consumidores e avaliações da base Olist.

As rotas são representadas pelos estados de origem e destino, sem reconstrução do trajeto físico.

As informações cadastrais não possuem versionamento histórico disponível, sendo assumidas como estáticas.

Durante a avaliação final, os históricos serão atualizados continuamente, respeitando a disponibilidade temporal dos eventos, enquanto os modelos permanecerão congelados.

## 7. Famílias experimentais

| Família | Descrição | Preditores brutos |
|---|---|---:|
| A | Informações individuais | 108 |
| B | Informações históricas principais | 502 |
| C | Informações individuais e históricas principais | 610 |
| C+ | Informações combinadas e grupo complementar | 664 |

A quantidade efetiva de atributos fornecidos aos modelos depende das transformações realizadas durante o pré-processamento.

## 8. Auditoria e rastreabilidade

A engenharia histórica produziu 652 atributos candidatos, dos quais 556 foram retidos após a remoção de constantes e duplicações exatas identificadas exclusivamente no treinamento.

As decisões individuais de retenção encontram-se registradas em:

`data/processed/atributos_historicos/integracao_treino_validacao/auditoria_atributos.parquet`

A análise de correlações encontra-se registrada em:

`data/processed/atributos_historicos/integracao_treino_validacao/correlacoes_amostrais.parquet`

A correlação elevada não foi utilizada como critério automático de exclusão.

O dicionário analítico individualizado deverá ser mantido em `docs/dicionario_atributos_historicos.csv`.