## Decisões metodológicas decorrentes da auditoria dos dados

### Unidade de análise e variável-alvo

A unidade de análise do estudo é o pedido (`order_id`), sendo admitida uma única observação por pedido na base analítica.

A variável-alvo é definida como binária:

- Classe 1: avaliação negativa, correspondente às notas 1 e 2.
- Classe 0: avaliação não negativa, correspondente às notas 3, 4 e 5.

### Tratamento de múltiplas avaliações

Foram identificados 547 pedidos associados a múltiplas avaliações, dos quais:

- 345 apresentam concordância entre as notas;
- 106 apresentam notas distintas, mas pertencentes à mesma classe;
- 96 apresentam avaliações pertencentes a classes distintas.

Considerando a natureza binária do problema de classificação, a consistência da variável-alvo é determinada pela concordância entre as classes, independentemente da concordância entre as notas originais.

Pedidos com avaliações pertencentes à mesma classe são consolidados em uma única observação. Pedidos com avaliações pertencentes a classes distintas são excluídos da população experimental.

### Elegibilidade temporal

O momento hipotético da previsão é definido como imediatamente após a entrega do pedido e antes da primeira resposta do consumidor à avaliação.

Para pedidos associados a múltiplas avaliações, utiliza-se o menor timestamp de resposta registrado como referência temporal.

São considerados elegíveis apenas os pedidos cuja primeira resposta tenha ocorrido estritamente após a entrega.

Essa restrição busca assegurar que os atributos logísticos utilizados pelo modelo estejam disponíveis no momento hipotético da previsão, evitando vazamento temporal de informação.

### Tratamento das inconsistências logísticas

Foram identificadas inconsistências cronológicas envolvendo as datas de postagem e entrega, além de valores extremos no intervalo entre a compra e o prazo limite de postagem.

Não serão realizadas correções arbitrárias dos timestamps originais.

Os atributos derivados de intervalos cronologicamente inválidos serão tratados como ausentes, sem implicar necessariamente a exclusão integral do pedido.

O atributo `shipping_limit_date` não será utilizado como preditor neste estudo piloto, considerando as inconsistências identificadas e a necessidade adicional de agregação na granularidade do pedido.

### Critérios de elegibilidade experimental

A população experimental é composta por pedidos que atendam cumulativamente aos seguintes critérios:

1. Status igual a `delivered`.
2. Data de entrega disponível.
3. Existência de pelo menos uma avaliação.
4. Ausência de conflito entre as classes das avaliações.
5. Disponibilidade do timestamp da primeira resposta.
6. Primeira resposta estritamente posterior à entrega.

### População experimental resultante

A aplicação cumulativa dos critérios de elegibilidade resultou em 91.001 pedidos únicos, correspondentes a 91,51% dos 99.441 pedidos da base original.

A distribuição da variável-alvo é composta por:

- Classe 0: 82.416 pedidos (90,57%).
- Classe 1: 8.585 pedidos (9,43%).

A distribuição original das classes na população elegível será preservada durante a construção da base analítica. Eventuais estratégias de tratamento do desbalanceamento serão avaliadas posteriormente, exclusivamente no contexto do treinamento dos modelos.

### Limitações decorrentes da seleção da população

A auditoria identificou uma concentração substancialmente maior de avaliações negativas entre os consumidores que responderam à avaliação antes da entrega.

Na granularidade dos registros de avaliações, a proporção de avaliações negativas foi de 76,60% entre as respostas anteriores à entrega e de 9,48% entre as respostas posteriores.

Consequentemente, a restrição temporal modifica a composição da população experimental e reduz a prevalência da classe negativa.

Os resultados do estudo devem ser interpretados no contexto de pedidos entregues cujas avaliações foram respondidas após a entrega, não sendo diretamente generalizáveis à totalidade dos pedidos ou consumidores da plataforma.

A previsão de avaliações negativas em momentos anteriores à entrega constitui uma possibilidade de investigação futura, exigindo uma definição distinta dos atributos disponíveis e da população experimental.

### Convenções temporais dos atributos logísticos

A engenharia de atributos identificou que todas as datas estimadas de entrega da população experimental possuem horário registrado como meia-noite.

Dessa forma, foram adotadas duas convenções temporais:

- Dias fracionários para representar a duração das etapas logísticas.
- Dias de calendário para representar o prazo estimado e o cumprimento da promessa de entrega.

Essa distinção evita classificar como atrasados os pedidos entregues durante o próprio dia prometido.

As inconsistências cronológicas são tratadas no nível dos atributos afetados, sem alteração dos timestamps originais ou exclusão adicional de pedidos.

Eventos de aprovação ou postagem registrados após a entrega são considerados temporalmente indisponíveis para os atributos que dependem desses eventos.

Valores extremos cronologicamente válidos são preservados durante a engenharia de atributos, uma vez que podem representar experiências logísticas efetivamente relevantes para o problema de pesquisa.

Eventuais transformações ou tratamentos adicionais serão avaliados posteriormente, no contexto do pré-processamento e da modelagem.

### Engenharia de atributos comerciais

Os atributos comerciais são construídos mediante agregação da tabela de itens na granularidade do pedido.

A população experimental apresenta cobertura integral na tabela de itens, sem duplicidades na chave composta, inconsistências nos identificadores sequenciais ou valores ausentes nas informações utilizadas.

A quantidade de itens é definida pela contagem dos registros associados ao pedido. As quantidades de produtos e vendedores distintos são calculadas com base na cardinalidade de seus respectivos identificadores.

Os valores de frete iguais a zero são considerados admissíveis. Valores monetários extremos admissíveis são preservados durante a engenharia de atributos.

A dimensão econômica do pedido é representada pelos preços dos produtos e pelos valores de frete registrados na tabela `items`, sem pressupor equivalência com os valores registrados na tabela `payments`.

A participação relativa do frete é definida pela razão entre o valor do frete e a soma dos valores dos produtos e fretes.

Os atributos derivados são mantidos inicialmente como candidatos a preditores, mesmo quando apresentam relações matemáticas entre si. A seleção definitiva será realizada durante a especificação dos experimentos.

### Engenharia de atributos de pagamento

Os atributos de pagamento são construídos mediante agregação da tabela `payments` na granularidade do pedido.

A população experimental apresenta cobertura integral nessa tabela, com 95.039 registros associados a 91.001 pedidos distintos.

Foram identificados 71 pedidos com identificadores sequenciais de pagamento iniciados em 2. Esses registros foram preservados, considerando a ausência de duplicidades e a correspondência monetária observada em todos os pedidos afetados, com tolerância de um centavo.

A regularidade dos identificadores sequenciais não é utilizada como atributo preditor.

Dois registros de cartão de crédito apresentam quantidade de parcelas igual a zero. Esses valores são considerados inválidos exclusivamente para a construção do atributo de parcelamento, preservando-se os pedidos e as demais informações disponíveis.

O parcelamento do pedido é representado pelo maior número de parcelas registrado entre os pagamentos considerados. A ausência ou invalidade de informações de parcelamento em algum desses registros é propagada para o atributo agregado.

Quatro registros de voucher com valor monetário igual a zero são preservados nos dados originais e na auditoria, mas desconsiderados na construção dos atributos preditores.

A quantidade de pagamentos e os indicadores de modalidade representam registros com contribuição monetária estritamente positiva.

A modalidade principal é definida pela maior contribuição monetária agregada por modalidade, utilizando valores expressos em centavos. Não foram identificados empates na população experimental.

### Correspondência entre valores comerciais e valores de pagamento

A comparação entre os valores comerciais e os valores registrados nos pagamentos identificou:

- 90.453 pedidos com valores equivalentes ao centavo.
- 261 pedidos com diferença absoluta de um centavo.
- 287 pedidos com diferença absoluta superior a um centavo.

A correspondência monetária, considerando tolerância de um centavo, representa aproximadamente 99,685% da população experimental.

As correlações observadas entre as duas representações monetárias foram de 0,9999856543 para Pearson e 0,9999700656 para Spearman.

Diante da elevada redundância, optou-se por manter o valor total dos produtos e fretes, derivado da tabela `items`, como representação monetária candidata a preditor.

O valor total dos pagamentos e as diferenças monetárias são utilizados exclusivamente para auditoria.

Embora tenha sido observada maior frequência de divergências em determinados grupos de parcelamento, os dados disponíveis não permitem identificar essas diferenças como juros, descontos, taxas ou ajustes financeiros específicos.

### Limitação temporal das informações de pagamento

A tabela `payments` não apresenta timestamps específicos dos registros de pagamento.

A utilização dos atributos derivados dessa tabela pressupõe que as informações representam condições de pagamento estabelecidas durante a transação comercial e disponíveis antes ou no momento hipotético da previsão.

Essa premissa não pode ser diretamente verificada.

A limitação deverá ser considerada na interpretação dos resultados e na avaliação da aplicabilidade dos modelos em cenários operacionais reais.

Nenhum pedido adicional é excluído durante a engenharia dos atributos de pagamento.

### Separação temporal dos conjuntos experimentais

Adotou-se uma estratégia de separação cronológica baseada na data efetiva de entrega dos pedidos, complementada pela restrição de disponibilidade temporal da variável-alvo.

A data da entrega representa o momento hipotético da previsão, enquanto a data da última resposta observada constitui uma aproximação conservadora da disponibilidade do rótulo consolidado.

Foram estabelecidos os seguintes conjuntos:

- Treinamento: pedidos entregues antes de 01/05/2018, com última resposta anterior a essa data.
- Validação: pedidos entregues entre 01/05/2018 e 30/06/2018, com última resposta anterior a 01/07/2018.
- Teste: pedidos entregues a partir de 01/07/2018, com avaliações conhecidas retrospectivamente.

A aplicação das restrições temporais resultou em:

| Conjunto | Quantidade de pedidos |
|---|---:|
| Treinamento | 63.277 |
| Validação | 12.484 |
| Teste | 13.745 |
| Retidos do treinamento | 734 |
| Retidos da validação | 761 |
| Total | 91.001 |

Os 1.495 pedidos retidos pelas restrições temporais permanecem na população analítica original, mas não integram as partições experimentais iniciais.

A população efetivamente utilizada nas três partições iniciais corresponde a 89.506 pedidos, representando 98,36% da população analítica.

A proporção de avaliações negativas corresponde a 9,75% no treinamento e 9,02% na validação.

Não foi realizada estratificação artificial, preservando-se as variações temporais observadas na distribuição das classes.

As duas representações categóricas utilizam exatamente os mesmos pedidos em cada partição.

O conjunto de teste permanece reservado para avaliação final, não sendo utilizado para seleção de atributos, estratégias de pré-processamento, algoritmos, hiperparâmetros ou limiares de classificação.

Reconhece-se que a utilização da última resposta observada não elimina integralmente as limitações decorrentes da definição retrospectiva da população elegível. A restrição de disponibilidade dos rótulos também pode introduzir diferenças de composição entre os pedidos retidos e os utilizados.

### Pré-processamento dos atributos

Foram estabelecidas três configurações experimentais de tratamento de ausências:

- I1: imputação dos atributos numéricos convencionais pela mediana do treinamento.
- I2: imputação pela mediana acompanhada de indicadores binários de ausência para os 26 atributos numéricos convencionais.
- I3: preservação das ausências numéricas para algoritmos que apresentam suporte nativo a valores ausentes.

Os atributos categóricos nominais recebem um rótulo explícito para informações desconhecidas e são posteriormente submetidos à codificação one-hot.

Categorias não observadas durante o treinamento são tratadas mediante a configuração `handle_unknown="ignore"`.

Na representação por proporções monetárias, pedidos com composição categórica desconhecida recebem um vetor de zeros acompanhado de um indicador binário específico de composição desconhecida.

Essa representação não constitui uma estimativa das proporções reais, mas uma codificação explícita da indisponibilidade da informação.

Os atributos numéricos convencionais são padronizados nos modelos lineares. Nos modelos baseados em árvores, suas escalas originais são preservadas.

Indicadores binários e proporções não são submetidos à padronização.

Não são realizadas remoção de valores extremos, discretização, transformação logarítmica ou seleção prévia de atributos nesta etapa.

Todos os procedimentos dependentes de parâmetros aprendidos são ajustados exclusivamente com os dados de treinamento, mediante pipelines reutilizáveis.

### Validação do pré-processamento

Foram construídos e validados dez pipelines, considerando as duas representações categóricas, as famílias de modelos e as estratégias de tratamento de ausências compatíveis.

As duas representações apresentaram a mesma dimensionalidade após o pré-processamento:

- I1: 112 atributos transformados.
- I2: 138 atributos transformados.
- I3: 112 atributos transformados.

As configurações I1 e I2 não apresentaram valores ausentes após a transformação.

Na configuração I3, foram preservadas 5.049 células ausentes no treinamento e 601 na validação, correspondentes exclusivamente aos atributos numéricos convencionais.

Foram preservados integralmente os 63.277 pedidos de treinamento e os 12.484 pedidos de validação.

O conjunto de teste não foi utilizado durante o ajuste ou a auditoria dos pipelines.

### Primeira rodada de experimentos preditivos

Foram realizados cinco experimentos iniciais, utilizando um classificador de referência baseado na prevalência das classes e quatro configurações de regressão logística.

Os experimentos foram realizados sem ponderação de classes, reamostragem ou otimização de hiperparâmetros.

Adotou-se Average Precision (AP) como métrica principal de comparação, complementada por ROC-AUC, precision, recall, F1-score, MCC, Brier Score e acurácia.

Todos os modelos foram ajustados exclusivamente com o conjunto de treinamento e avaliados no conjunto de validação.

| Experimento | Representação | Imputação | AP | ROC-AUC |
|---|---|---|---:|---:|
| E001 — DummyClassifier | Proporções monetárias | I1 | 0,09020 | 0,50000 |
| E002 — Regressão logística | Categoria principal | I1 | 0,19962 | 0,66714 |
| E003 — Regressão logística | Proporções monetárias | I1 | 0,19948 | 0,66734 |
| E004 — Regressão logística | Categoria principal | I2 | 0,19939 | 0,66658 |
| E005 — Regressão logística | Proporções monetárias | I2 | 0,19901 | 0,66697 |

A melhor configuração de regressão logística apresentou Average Precision aproximadamente 2,21 vezes superior à referência mínima, evidenciando capacidade preditiva preliminar dos atributos construídos.

As diferenças observadas entre as representações categóricas foram numericamente pequenas, não sendo estabelecida superioridade estatística de nenhuma delas.

Os indicadores adicionais de ausência não proporcionaram ganhos de AP ou ROC-AUC nas configurações de regressão logística avaliadas.

Com base nesses resultados preliminares, prioriza-se a representação por proporções monetárias e a imputação simples nos experimentos subsequentes, preservando-se as demais configurações para comparações complementares.

O limiar convencional de classificação de 0,5 apresentou recall inferior a 3,3% em todas as configurações de regressão logística.

Esse resultado reforça a necessidade de investigar limiares alternativos, estratégias de tratamento do desbalanceamento e métricas de priorização de pedidos.

O conjunto de teste permaneceu reservado.

### Experimentos complementares de representação e tratamento de ausências

Foram concluídos os experimentos iniciais com XGBoost e as comparações complementares envolvendo representação categórica e tratamento de ausências.

| Experimento | Algoritmo | Representação | Imputação | AP | ROC-AUC | Brier Score |
|---|---|---|---|---:|---:|---:|
| E009 | XGBoost | Proporções monetárias | I3 | 0,20826 | 0,66733 | 0,07778 |
| E010 | Random Forest | Categoria principal | I1 | 0,21144 | 0,67004 | 0,07790 |
| E011 | Random Forest | Proporções monetárias | I2 | 0,21441 | 0,67284 | 0,07773 |
| E012 | XGBoost | Proporções monetárias | I1 | 0,21034 | 0,66782 | 0,07769 |

A Random Forest com proporções monetárias e indicadores de ausência apresentou a maior Average Precision entre os 12 experimentos iniciais.

O XGBoost com imputação simples apresentou o menor Brier Score observado.

Na Random Forest, a representação por proporções monetárias apresentou ganho absoluto de 0,001814 em AP em relação à categoria principal.

A inclusão de indicadores de ausência na Random Forest apresentou ganho absoluto de 0,001157 em AP, diferentemente do comportamento observado na regressão logística.

Reconhece-se que a inclusão dos indicadores modifica a dimensionalidade do espaço de atributos e, consequentemente, pode modificar o número de atributos candidatos às divisões das árvores.

No XGBoost, a imputação simples apresentou AP superior ao tratamento nativo de ausências, com diferença absoluta de 0,002077.

As diferenças observadas são descritivas, não sendo estabelecida superioridade estatística entre as configurações.

A avaliação de priorização apresentou os seguintes melhores resultados:

| Fração priorizada | Experimento | Pedidos | Negativas identificadas | Precision | Recall | Lift |
|---|---|---:|---:|---:|---:|---:|
| 5% | E011 | 625 | 208 | 33,28% | 18,47% | 3,69 |
| 10% | E006 | 1.249 | 332 | 26,58% | 29,48% | 2,95 |
| 20% | E011 | 2.497 | 498 | 19,94% | 44,23% | 2,21 |

Prioriza-se a representação por proporções monetárias nos experimentos subsequentes, considerando suas propriedades conceituais e a ausência de perda material de desempenho nas comparações realizadas.

A Random Forest e o XGBoost constituem os principais candidatos à etapa de otimização, mantendo-se a regressão logística como referência linear.

O conjunto de teste permaneceu reservado.

### Tratamento do desbalanceamento das classes

Foram avaliadas estratégias de ponderação de classes e Random Oversampling, mantendo-se a representação por proporções monetárias e os hiperparâmetros dos respectivos modelos de referência.

A ponderação de classes foi realizada mediante frequência inversa das classes nos modelos de regressão logística e Random Forest. No XGBoost, utilizou-se o parâmetro `scale_pos_weight`, calculado pela razão entre as frequências das classes majoritária e minoritária no treinamento.

Os pesos obtidos foram:

- Classe 0: 0,554031.
- Classe 1: 5,126965.
- `scale_pos_weight`: 9,253930.

O Random Oversampling foi realizado com razão minoritária/majoritária de 0,5 e semente 42.

O pré-processamento foi ajustado sobre a distribuição original do treinamento, anteriormente à reamostragem.

A reamostragem preservou as 57.106 observações da classe majoritária e aumentou a quantidade de observações da classe minoritária de 6.171 para 28.553, mediante replicação de 22.382 registros.

As distribuições originais das partições de validação e teste foram preservadas.

Não foram utilizadas estratégias de geração sintética de observações.

### Resultados dos experimentos de balanceamento

| Experimento | Referência | Estratégia | AP | ROC-AUC | Brier Score |
|---|---|---|---:|---:|---:|
| E013 | E003 | Ponderação | 0,19991 | 0,67123 | 0,20822 |
| E014 | E006 | Ponderação | 0,21039 | 0,67615 | 0,13745 |
| E015 | E011 | Ponderação | 0,20961 | 0,67619 | 0,14217 |
| E016 | E012 | Ponderação | 0,20760 | 0,66795 | 0,20122 |
| E017 | E011 | Oversampling | 0,21011 | 0,67919 | 0,09524 |
| E018 | E012 | Oversampling | 0,20853 | 0,66750 | 0,12326 |

Somente a regressão logística ponderada apresentou aumento de Average Precision em relação ao respectivo modelo de referência, com ganho absoluto de 0,000438.

Os demais experimentos apresentaram redução de AP.

Cinco dos seis experimentos apresentaram aumento de ROC-AUC, destacando-se E017, que apresentou o maior valor observado dessa métrica até esta etapa.

Todos os modelos balanceados apresentaram aumento do recall no limiar de classificação de 0,5, acompanhado de redução da precision.

Todos os experimentos de balanceamento apresentaram deterioração do Brier Score em relação aos respectivos modelos de referência.

A análise de priorização dos 5%, 10% e 20% dos pedidos com maior risco estimado não apresentou ganhos generalizados decorrentes do balanceamento.

Os melhores resultados gerais de priorização permaneceram associados a modelos sem balanceamento.

A Random Forest E011 permaneceu como a configuração de maior Average Precision, com valor de 0,21441.

Os resultados evidenciam a necessidade de distinguir capacidade discriminativa, qualidade probabilística e desempenho decisório dependente do limiar.

As diferenças observadas são descritivas, não sendo estabelecida superioridade estatística entre as configurações.

O conjunto de teste permaneceu reservado.

### Otimização temporal de hiperparâmetros

A otimização de hiperparâmetros foi realizada para Random Forest e XGBoost, utilizando a representação por proporções monetárias e sem aplicação de estratégias de balanceamento.

Foi empregada busca aleatória reproduzível, com semente 42, mediante validação cruzada temporal interna ao conjunto original de treinamento.

Foram estabelecidos três folds com janelas expansivas e validações correspondentes aos meses de fevereiro, março e abril de 2018.

A inclusão de pedidos no treinamento interno exigiu que tanto a entrega quanto a última resposta de avaliação observada fossem anteriores ao início da respectiva janela de validação.

A inclusão na validação interna exigiu que a entrega pertencesse ao mês correspondente e que a última resposta de avaliação observada fosse anterior ao encerramento da janela.

| Fold | Treinamento | Validação | Avaliações negativas na validação |
|---|---:|---:|---:|
| 1 | 44.749 | 4.784 | 498 |
| 2 | 50.310 | 5.593 | 618 |
| 3 | 56.669 | 6.072 | 625 |

O pré-processamento foi ajustado independentemente em cada fold, utilizando exclusivamente o respectivo treinamento interno.

Foram avaliadas 20 configurações aleatórias por algoritmo, além de três configurações de referência, totalizando 43 configurações e 129 ajustes internos.

O critério de seleção foi a média aritmética da Average Precision dos três folds.

A configuração selecionada para Random Forest foi RF_13, com imputação I2, 200 estimadores, profundidade máxima de 10, mínimo de 20 amostras por folha e max_features de 0,5.

A configuração selecionada para XGBoost foi XGB_09, com imputação I1, 100 estimadores, profundidade máxima de 4, learning rate de 0,05, min_child_weight de 1, subsample de 0,7, colsample_bytree de 0,7 e reg_lambda de 10.

As configurações selecionadas foram reajustadas sobre o treinamento original completo e avaliadas na validação externa, originando os experimentos E019 e E020.

| Experimento | AP interna média | AP externa | ROC-AUC externa | Brier externo |
|---|---:|---:|---:|---:|
| E019 | 0,28103 | 0,21114 | 0,66687 | 0,07780 |
| E020 | 0,28333 | 0,21037 | 0,66811 | 0,07760 |

Os ganhos observados durante a otimização interna não se reproduziram de maneira expressiva na validação externa.

O experimento E011 permaneceu como a configuração de maior Average Precision externa, com valor de 0,21441.

O experimento E020 apresentou o menor Brier Score observado até esta etapa.

Na análise de priorização, E019 apresentou o melhor resultado para os 5% dos pedidos com maior risco estimado, identificando 212 avaliações negativas, com lift de 3,76072.

E020 apresentou o melhor resultado para os 10% dos pedidos priorizados, identificando 334 avaliações negativas.

As diferenças observadas possuem caráter descritivo, não sendo estabelecida superioridade estatística entre as configurações.

A diferença de desempenho entre as validações internas e externa evidencia a importância da avaliação temporal, mas não constitui, isoladamente, evidência conclusiva de concept drift.

O conjunto de teste permaneceu reservado.

### Análise da contribuição preditiva dos grupos de atributos

Foram realizados experimentos incrementais e de ablação utilizando as configurações E011 (Random Forest, I2) e E020 (XGBoost, I1), mantendo fixos os hiperparâmetros, as partições temporais e as estratégias de pré-processamento.

Os 108 atributos foram organizados em cinco grupos:

| Grupo | Quantidade de atributos |
|---|---:|
| Comerciais | 9 |
| Pagamento | 8 |
| Produtos e categorias | 81 |
| Geografia e vendedores | 3 |
| Logística | 7 |

A análise incremental considerou a inclusão cumulativa dos grupos na ordem apresentada. Essa ordem foi estabelecida convencionalmente, não representando necessariamente a disponibilidade histórica das informações.

| Configuração | AP — E011 | AP — E020 |
|---|---:|---:|
| G1 | 0,18120 | 0,19998 |
| G2 | 0,18811 | 0,19869 |
| G3 | 0,21131 | 0,19397 |
| G4 | 0,21034 | 0,19726 |
| G5 | 0,21441 | 0,21037 |

A análise de ablação consistiu na remoção individual de cada grupo, seguida do reajuste do pipeline sobre o treinamento original.

| Grupo removido | Δ AP — E011 | Δ AP — E020 |
|---|---:|---:|
| Comerciais | −0,02768 | −0,01598 |
| Pagamento | +0,00035 | −0,00073 |
| Produtos | −0,01485 | −0,00102 |
| Geografia | −0,00415 | −0,00067 |
| Logística | −0,00406 | −0,01311 |

A remoção dos atributos comerciais produziu a maior redução de Average Precision em ambos os algoritmos.

Os atributos relacionados aos produtos apresentaram maior contribuição observada na Random Forest, enquanto os atributos logísticos apresentaram contribuição mais expressiva no XGBoost.

As informações de pagamento apresentaram contribuição marginal nas configurações investigadas.

O XGBoost utilizando exclusivamente os nove atributos comerciais apresentou AP de 0,19998, equivalente a 95,06% do valor obtido pela configuração completa. Esse resultado sugere potencial para investigações futuras sobre parcimônia e disponibilidade antecipada de atributos.

Os resultados possuem caráter descritivo. A contribuição incremental depende da ordem de inclusão dos grupos, e a análise de ablação pode refletir redundâncias, interações e alterações na dimensionalidade dos modelos.

Não foram estabelecidas relações causais ou diferenças estatisticamente significativas.

Foram concluídos 20 ajustes adicionais, incluindo a reprodução das configurações completas. As probabilidades reproduzidas apresentaram diferença máxima de aproximadamente 1,67 × 10⁻¹⁶ para E011 e diferença nula para E020 em relação ao checkpoint anterior.

Os resultados foram persistidos em `data/processed/checkpoints/checkpoint_grupos.joblib`.

As configurações completas E011 e E020 foram mantidas como candidatas principais para as etapas subsequentes.

O conjunto de teste permaneceu reservado.

## Ampliação do escopo experimental — atributos históricos

Após a conclusão dos experimentos com informações individuais dos pedidos, decidiu-se ampliar o escopo da investigação para incorporar informações históricas dos agentes do marketplace.

A ampliação constitui uma segunda etapa exploratória, motivada pelo desempenho observado nos experimentos anteriores e pela disponibilidade de informações históricas identificada na auditoria preliminar.

### Desenho experimental

- Experimento A: informações individuais dos pedidos.
- Experimento B: informações históricas dos agentes do marketplace.
- Experimento C: combinação das informações individuais e históricas.

Serão preservados os experimentos anteriores, a definição da variável-alvo, a população preditiva e as partições temporais.

### Grupos históricos selecionados

- Vendedores.
- Produtos.
- Categorias de produtos.
- Relações vendedor × categoria.
- Rotas logísticas.
- Contexto global do marketplace.

A relação vendedor × produto será considerada uma investigação complementar. O histórico individual dos consumidores não será priorizado devido à baixa cobertura observada.

### Diretrizes metodológicas

Serão investigados históricos acumulados e janelas móveis de 30 e 90 dias.

Os atributos deverão respeitar a disponibilidade temporal dos eventos, excluindo informações simultâneas ou posteriores ao instante de predição e informações do próprio pedido.

Serão investigadas técnicas de suavização estatística utilizando referências globais temporalmente disponíveis, assim como estratégias de agregação para pedidos associados a múltiplos agentes.

### Decisão pendente

A estratégia de consolidação de múltiplas avaliações de um mesmo pedido para construção da reputação histórica permanece em investigação.

A utilização exclusiva da primeira avaliação válida conhecida não foi aprovada como regra definitiva.

### Consolidação dinâmica das avaliações históricas

Foi aprovada a consolidação dinâmica por concordância das avaliações históricas.

O estado reputacional de cada pedido será determinado exclusivamente pelas avaliações válidas conhecidas antes do instante de predição.

Cada pedido contribuirá uma única vez por agente associado. Avaliações concordantes quanto à classe negativa ou não negativa serão consolidadas. Pedidos com avaliações conflitantes entre classes serão excluídos do cálculo da taxa negativa a partir do momento em que o conflito se tornar conhecido, sendo contabilizados separadamente.

A implementação deverá preservar a evolução temporal dos estados, sem alterações retrospectivas decorrentes de informações futuras.

### Referência temporal das janelas reputacionais

Foi aprovada a utilização da última resposta válida conhecida antes do instante de predição como referência temporal para as janelas móveis reputacionais.

Serão consideradas três abrangências temporais:

- Histórico acumulado.
- Janela móvel de 30 dias.
- Janela móvel de 90 dias.

A inclusão nas janelas móveis será determinada pela última resposta conhecida, considerando o limite inferior inclusivo e o instante de predição exclusivo.

Uma nova resposta poderá atualizar o estado reputacional do pedido e renovar sua presença nas janelas móveis, sem duplicar sua contribuição.

A definição original da variável-alvo, a população preditiva e as partições experimentais permanecem inalteradas.

### Validação do motor reputacional dinâmico

O motor de consolidação dinâmica das avaliações foi implementado e validado mediante testes sintéticos e comparação independente por força bruta em uma amostra de 20 associações pedido–vendedor, considerando as três abrangências temporais.

Foram identificadas 83.692 respostas válidas anteriores ao último instante de predição considerado nesta etapa, correspondentes a 83.170 pedidos históricos. Entre esses pedidos, 92 apresentaram transição para o estado de conflito entre classes.

Foram construídos 58 atributos reputacionais dos vendedores, preservando os 75.761 pedidos das partições de treinamento e validação.

A suavização com referência global temporal e intensidade provisória de 20 observações permitiu obter estimativas da taxa negativa histórica para todos os pedidos considerados.

As médias das taxas negativas históricas suavizadas apresentaram diferenças entre as partições de treinamento e validação, indicando mudança na distribuição desses atributos ao longo do tempo.

A capacidade preditiva incremental dos atributos históricos permanece sujeita à avaliação experimental.

O conjunto de teste permanece reservado.

### Engenharia histórica de produtos e categorias

Foram construídos 62 atributos históricos de produtos e 108 atributos históricos de categorias, preservando integralmente os 75.761 pedidos de treinamento e validação.

Para produtos, foram considerados históricos operacionais acumulados e janelas móveis de 30 e 90 dias, enquanto os atributos reputacionais foram restritos ao histórico acumulado nesta etapa.

Para categorias, foram consideradas as três abrangências temporais tanto para atributos operacionais quanto reputacionais.

Os resultados demonstraram maior profundidade histórica das categorias em relação aos produtos, justificando a utilização de suavização estatística para reduzir a instabilidade das estimativas associadas a agentes com poucas observações.

Foram observadas diferenças nas distribuições das taxas negativas históricas entre as partições e entre as janelas temporais.

As ausências decorrentes da inexistência de observações históricas foram preservadas para posterior tratamento experimental.

Os testes de consistência, comparação reputacional por força bruta e persistência foram aprovados.

Como possibilidade de investigação futura, registra-se a suavização hierárquica da reputação dos produtos utilizando a reputação histórica de suas respectivas categorias.

O conjunto de teste permanece reservado.

### Engenharia histórica das relações entre agentes

Foram construídos 108 atributos históricos da relação vendedor × categoria e 68 atributos da relação vendedor × produto, preservando integralmente os 75.761 pedidos de treinamento e validação.

A relação vendedor × categoria apresentou maior profundidade histórica, com medianas de 27 e 41 pedidos concordantes anteriores nas partições de treinamento e validação, respectivamente.

Para a relação vendedor × produto, essas medianas foram de 1 e 2 pedidos, respectivamente.

Os resultados reforçam a decisão de manter vendedor × categoria como grupo principal e vendedor × produto como grupo experimental complementar.

Foram utilizadas as três abrangências temporais para os atributos operacionais de ambas as relações. Para os atributos reputacionais, foram utilizadas as três abrangências na relação vendedor × categoria e apenas o histórico acumulado na relação vendedor × produto.

As ausências decorrentes da escassez de observações históricas foram preservadas.

Os testes de consistência, comparação reputacional por força bruta e persistência foram aprovados.

A contribuição preditiva dessas relações será investigada posteriormente.

O conjunto de teste permanece reservado.

### Engenharia histórica das rotas logísticas e do marketplace

Foram construídos 108 atributos históricos das rotas logísticas e 55 atributos históricos do marketplace, preservando integralmente os 75.761 pedidos de treinamento e validação.

As rotas foram representadas pelos pares de estados de origem e destino, sem inferência dos trajetos físicos das entregas.

Foram consideradas as abrangências temporais acumulada, de 30 dias e de 90 dias para os atributos operacionais e reputacionais.

O marketplace foi representado como um agente global. Foram removidas 53 duplicações estruturais decorrentes das agregações de um único agente, após verificação de igualdade.

Foram observadas diferenças nas distribuições das taxas negativas históricas entre as partições e as abrangências temporais. A ocorrência de padrões semelhantes em diferentes grupos sugere a possibilidade de influência de condições globais do marketplace, hipótese que permanece sujeita à investigação experimental.

A construção dos grupos históricos resultou em 652 atributos preliminares, sendo 584 pertencentes aos grupos principais e 68 ao grupo complementar vendedor × produto.

A integração com os 108 atributos individuais originais resulta em um inventário bruto de 760 atributos candidatos, anterior à auditoria de constantes e redundâncias.

O conjunto de teste permanece reservado.

### Auditoria estrutural e integração dos atributos históricos

A engenharia histórica resultou em 652 atributos candidatos, distribuídos entre os grupos principais e o grupo complementar vendedor × produto.

A auditoria estrutural foi realizada exclusivamente com base na partição de treinamento, resultando na remoção de nove atributos constantes e 87 atributos exatamente duplicados.

Foram retidos 556 atributos históricos, sendo 502 principais e 54 complementares, correspondendo a uma redução dimensional de 14,72%.

A análise de correlação de Pearson, realizada sobre uma amostra de 5.000 pedidos de treinamento com semente aleatória 42, identificou 846 pares com correlação absoluta igual ou superior a 0,98.

Nenhum atributo foi removido exclusivamente em função de correlação elevada.

A integração preservou os 63.277 pedidos de treinamento e os 12.484 pedidos de validação, sem alterações na variável-alvo ou nas partições experimentais.

Foram consolidadas as seguintes famílias de informações:

- A: 108 atributos individuais.
- B: 502 atributos históricos principais.
- C: 610 atributos individuais e históricos principais.
- C+: 664 atributos, incluindo o grupo histórico complementar.

Os arquivos resultantes foram persistidos e submetidos a verificações de releitura e igualdade.

Nenhuma seleção baseada em desempenho preditivo foi realizada nesta etapa.

A auditoria estrutural não constitui, isoladamente, uma demonstração de ausência de vazamento temporal.

O conjunto de teste permanece reservado para avaliação final.

### Protocolo experimental da ampliação histórica

A primeira rodada experimental da ampliação histórica será composta pela comparação entre três famílias de informações: atributos individuais (A), atributos históricos principais (B) e atributos individuais combinados com históricos principais (C).

Serão reutilizadas as configurações dos experimentos E003, E011 e E020, correspondentes à regressão logística, Random Forest e XGBoost, respectivamente.

Os seis novos experimentos serão identificados como E021 a E026.

A Average Precision permanecerá como métrica principal de comparação.

Não serão realizadas novas exclusões de atributos exclusivamente por correlação elevada, nem novas buscas de hiperparâmetros na primeira rodada.

O processamento será sequencial, com conversão para float32 quando compatível e persistência de checkpoints após cada treinamento.

A contribuição do grupo complementar vendedor × produto será investigada após a comparação principal.

Durante a avaliação final, os atributos históricos serão atualizados continuamente, incorporando exclusivamente eventos disponíveis antes de cada instante de predição. O modelo, os parâmetros de pré-processamento, a calibração e os limiares permanecerão congelados.

O conjunto de teste permanecerá reservado até a definição definitiva do protocolo de avaliação.

A ampliação histórica constitui uma segunda fase exploratória da investigação, motivada pelos resultados obtidos na fase experimental inicial.


### Investigação de ensembles

Foram avaliadas três estratégias de combinação de modelos
(E027–E029), utilizando pesos iguais e sem ajuste adicional.

Nenhuma estratégia superou a Average Precision do E026.
Entretanto, o E029 apresentou melhoria relativa de 5,50%
na precisão da priorização dos 5% dos pedidos de maior risco.

Optou-se por não realizar otimização adicional dos pesos,
preservando os resultados para discussão científica e
mantendo o E026 como principal candidato até a conclusão
da investigação complementar.

## Encerramento da fase exploratória e preparação da avaliação final

### Decisões consolidadas

- A fase exploratória foi encerrada após 30 experimentos identificados (E001–E030), além dos ajustes internos da otimização temporal e das investigações de contribuição dos atributos.
- As famílias A (108 atributos), B (502), C (610) e C+ (664) e todas as configurações e resultados anteriores permanecem documentados. Não serão realizadas novas buscas de modelos, hiperparâmetros, balanceamento ou atributos com base na mesma validação.
- O bloco complementar vendedor × produto acrescentou 54 atributos históricos à família C. E030 manteve a configuração XGBoost/I1 do E026 e atingiu AP 0,237018, frente a 0,236128 de E026 (melhoria relativa de 0,377%, ou aproximadamente 0,089 ponto percentual de AP). A melhoria relativa de AP frente a E011 (melhor configuração da fase inicial) foi de 10,545%. A magnitude pequena do ganho incremental não implica significância estatística.
- E030 será o candidato principal por apresentar a maior AP observada na validação. E026 será apresentado como alternativa mais parcimoniosa. O E029 foi superior na priorização retrospectiva dos 5% mais arriscados, mas nenhum ensemble superou o E030 ou o E026 em AP; os resultados dos ensembles permanecerão documentados, sem nova otimização de pesos.
- Manter a população elegível, os cortes temporais, a variável-alvo e a restrição de disponibilidade dos rótulos. O conjunto de teste continua reservado (13.745 pedidos esperados), sem uso de seus resultados para qualquer seleção.
- As análises de ampliação histórica, ensembles e vendedor × produto foram motivadas pelos resultados exploratórios e não serão descritas como hipóteses confirmatórias previamente registradas.

### Protocolo proposto para o notebook 06 — sujeito à revisão antes da autorização de teste

1. **Finalistas e comparadores.** E011 (RF/A, melhor AP inicial), E020 (XGB/A), E023 (XGB/B), E026 (XGB/C) e E030 (XGB/C+, principal). Os quatro XGBoost preservam a configuração de hiperparâmetros da referência E020, observadas as diferenças de precisão numérica e representação dos pipelines originais. O Dummy permanece referência de prevalência. Nenhum novo modelo será selecionado com base no teste.
2. **Incerteza.** Intervalos percentis de 95% por bootstrap pareado de blocos móveis de sete dias de entrega consecutivos, 1.000 réplicas e semente 42, aplicados à AP bruta, às diferenças absolutas e aos ganhos relativos. Os mesmos blocos são usados para todos os modelos. Os intervalos na validação são condicionais às previsões já ajustadas e às escolhas exploratórias; não corrigem viés de seleção, não abrangem a variabilidade de retreinamento e não constituem confirmação independente.
3. **Política de ajuste do classificador.** Reproduzir o modelo e o pré-processamento originais sobre os 63.277 pedidos de treino, com rótulos disponíveis antes de 01/05/2018. Não realizar refit com a validação para manter a correspondência com os escores usados na calibração; verificar reprodução dos escores e registrar os parâmetros e versões. Transformações estatísticas permanecem ajustadas exclusivamente no treino.
4. **Calibração temporal.** Dividir a validação existente de 12.484 pedidos em (a) entregas de maio cuja última resposta seja anterior a 01/06/2018, para ajuste da sigmoide; (b) maio retido por indisponibilidade do rótulo nesse novo corte; (c) entregas de junho, com rótulos disponíveis antes de 01/07/2018, para comparação e definição de limiares. A retenção adicional afeta somente o ajuste de calibração; as métricas exploratórias e os intervalos continuam calculados sobre a validação original.
5. **Seleção do calibrador.** Comparar identidade (probabilidade bruta) com sigmoide logística ajustada sobre logit da probabilidade bruta, com epsilon 1e-6, C=1e6 e sem balanceamento. Selecionar sigmoide apenas se a inclinação for positiva e o Brier Score de junho for inferior; caso contrário manter identidade. Log-loss e curvas de calibração são diagnósticos. Não reajustar a sigmoide em junho. O desempenho de junho é descritivo, pois orienta as decisões pré-teste.
6. **Limiar de classificação e cenários operacionais.** Definir, para cada modelo, limiar que maximiza F1 em junho (desempate pelo maior limiar) e limiares correspondentes à priorização nominal de 5%, 10% e 20% dos pedidos de junho. Utilizar p >= limiar fixado, com todos os empates; a fração efetiva pode variar no teste. Reportar limiar 0,5 apenas como referência. A comparação retrospectiva de top-k com orçamento exato é distinta de um limiar fixo de aplicação prospectiva. Os cenários não supõem capacidade operacional efetivamente contratada nem função de custo conhecida.
7. **Avaliação final reservada.** Congelar parâmetros, seleção de atributos, imputadores, codificadores, calibradores, limiares e política de avaliação antes de consultar resultados do teste. Reconstruir os atributos históricos dos 13.745 pedidos-alvo do teste com o motor temporal e a lista de atributos aprovados. Utilizar eventos de compras, entregas e respostas estritamente anteriores a cada predição, inclusive eventos observados durante o próprio teste, excluindo o próprio pedido e qualquer informação futura. Não ajustar modelos ou transformações durante o teste. Auditar a reconstrução temporal e comparar os finalistas sem reabrir a fase exploratória.
8. **Generalização e interpretação.** Reportar AP como métrica principal de discriminação, com ROC-AUC, Brier, log-loss, métricas em limiares fixos e priorização retrospectiva como complementos. Comparar os ganhos sobre E011 e entre famílias XGBoost. Interpretar a AP como métrica de ranking e não como precisão pontual; os resultados são condicionais à população elegível, que exclui avaliações anteriores à entrega, e não implicam inferência causal ou eficácia de uma intervenção.

### Artefatos e controle

O notebook 06, seções 1–5, lê exclusivamente as probabilidades e rótulos de validação já persistidos e as datas correspondentes. Os resultados são persistidos em `data/processed/checkpoints/notebook06/`, incluindo `protocolo_preliminar.json` com `teste_autorizado=false`, intervalos de confiança, resultados de calibração e limiares. A definição final, com as configurações e valores resultantes, será registrada após a revisão dos outputs. As seções 6–8 serão implementadas antes da avaliação de teste, após essa revisão.

O notebook 07 será dedicado à interpretabilidade e análise das limitações.

## Congelamento do protocolo de avaliação final

### Seleção dos modelos

A fase de exploração foi encerrada após E030. Foram definidos cinco finalistas, sem reajuste de hiperparâmetros:

| Experimento | Configuração | Família | Papel |
|---|---|---|---|
| E011 | Random Forest, I2 | A | Melhor AP da fase inicial |
| E020 | XGBoost, I1 | A | Referência para a comparação entre famílias |
| E023 | XGBoost, I1 | B | Históricos isolados |
| E026 | XGBoost, I1 | C | Combinação principal; alternativa mais parcimoniosa |
| E030 | XGBoost, I1 | C+ | Candidato principal selecionado por AP |

O E001 (Dummy) permanece referência de prevalência, com probabilidade constante igual à prevalência do treino. Os ensembles não foram selecionados para a avaliação final; seus resultados exploratórios permanecem documentados.

Os modelos serão reconstruídos com os 63.277 pedidos do treino original e a configuração efetivamente utilizada em cada experimento. A validação não será incorporada ao ajuste do classificador. O pré-processamento será ajustado exclusivamente no treino, com ordenação e precisão numérica originais. A configuração do E020 é recuperada do checkpoint de otimização, incluindo parâmetros de paralelismo; os modelos históricos mantêm a configuração do notebook 05. A equivalência das probabilidades e métricas de validação é pré-condição para congelamento.

### Incerteza dos resultados da validação

Foram obtidas 1.000 réplicas válidas por bootstrap pareado de blocos temporais móveis de sete dias. Os intervalos percentis de 95% são calculados condicionalmente às probabilidades dos modelos já ajustados e não incorporam variabilidade decorrente de novos treinamentos ou correção do viés de seleção exploratória.

| Comparação | Ganho relativo em AP | IC95% do ganho |
|---|---:|---:|
| E023 vs. E020 | -6,23% | [-19,56%; 11,89%] |
| E026 vs. E020 | 12,24% | [4,17%; 20,70%] |
| E026 vs. E023 | 19,70% | [7,59%; 32,56%] |
| E030 vs. E026 | 0,38% | [-1,63%; 2,07%] |
| E026 vs. E011 | 10,13% | [3,09%; 18,61%] |
| E030 vs. E011 | 10,54% | [3,63%; 18,24%] |
| E030 vs. E020 | 12,67% | [4,82%; 20,10%] |

O ganho observado na combinação das famílias A e B é mais consistente que o ganho incremental da relação vendedor × produto. Não há evidência conclusiva de superioridade do E030 sobre E026, pois o intervalo da diferença de AP inclui zero. A decisão de manter E030 como candidato principal segue o critério de maior AP de validação previamente adotado, sem desconsiderar a maior parcimônia de E026. Os ganhos deverão ser confrontados com a avaliação independente de teste.

### Calibração temporal e limiares aprovados

Dos 12.484 pedidos da validação original, 6.495 entregues em maio de 2018 tiveram última resposta anterior a 01/06/2018 e compuseram o ajuste dos calibradores. Outros 245 pedidos de maio não tinham rótulo consolidado disponível nesse corte. Os 5.744 pedidos de junho de 2018, com 539 avaliações negativas e última resposta anterior a 01/07/2018, compuseram a seleção da calibração pelo Brier Score e dos limiares. Esta avaliação de junho é descritiva por ter participado da seleção.

| Modelo | Calibração selecionada | F1 máximo | Capacidade nominal 5% | Capacidade nominal 10% | Capacidade nominal 20% |
|---|---|---:|---:|---:|---:|
| E011 | Sigmoide | 0,13990 | 0,22737 | 0,17249 | 0,12042 |
| E020 | Identidade | 0,17381 | 0,24343 | 0,17205 | 0,11352 |
| E023 | Sigmoide | 0,14368 | 0,19025 | 0,13923 | 0,10451 |
| E026 | Identidade | 0,16361 | 0,25107 | 0,17669 | 0,11992 |
| E030 | Sigmoide | 0,16236 | 0,24994 | 0,16877 | 0,10710 |

Os valores são arredondados para documentação. Os parâmetros sigmoides e os limiares completos do protocolo persistido prevalecem para a reprodução. O critério principal de classificação binária é o limiar de maximização do F1; os demais representam cenários de priorização nominal, podendo selecionar proporções diferentes no teste. O limiar 0,5 é referência descritiva. A AP sobre probabilidades brutas permanece métrica primária para discriminação.

### Reconstrução temporal dos atributos do teste

O conjunto de teste compreende os 13.745 pedidos elegíveis com entrega a partir de 01/07/2018. A construção dos atributos não utiliza a variável-alvo do pedido a ser previsto. São aplicadas as mesmas funções operacionais e reputacionais do notebook 04, com eventos estritamente anteriores à entrega-alvo, exclusão do próprio pedido, janelas acumulada, de 30 e 90 dias segundo o grupo, consolidação dinâmica e suavização temporal global. Os históricos podem incorporar eventos já observados durante o período do teste, inclusive avaliações anteriores de outros pedidos, sem atualizar os parâmetros dos classificadores.

A lista de atributos históricos retidos (502 principais e 54 complementares) é aquela definida no treino. A equivalência da reconstrução é auditada em 128 pedidos amostrados das partições de desenvolvimento e os agregadores temporais são confrontados com uma reconstrução direta de eventos em amostras de consultas de teste. As características individuais são integradas sem o alvo.

Os pesos dos modelos, transformações, calibradores e limiares permanecem congelados. As probabilidades do teste são persistidas antes da abertura dos rótulos de avaliação. Os resultados serão reportados para todos os finalistas e a referência Dummy, sem selecionar modelos ou reabrir a etapa exploratória em função dos resultados do teste.

### Métricas da avaliação final

- AP e ROC-AUC sobre os escores brutos; AP e ROC-AUC após calibração como controles de ordenação.
- Brier Score e log-loss antes e após a calibração selecionada.
- Diferenças absolutas e relativas de AP, com intervalos de confiança pareados em blocos temporais.
- Precisão, recall, F1, MCC, acurácia e matriz de confusão nos limiares congelados.
- Priorização retrospectiva com orçamento exato de 5%, 10% e 20%, desempate crescente por identificador do pedido. Esta análise é distinta dos limiares fixos.
- Comparações entre famílias A/B/C/C+, frente ao E011 e à referência Dummy, e evolução temporal validação-teste.

### Implicações práticas: falsos positivos e priorização preventiva

A aplicação de um classificador a avaliações negativas deve considerar o custo, a reversibilidade e o potencial de incômodo das intervenções. Um falso positivo denota um pedido sinalizado que não recebeu avaliação negativa observada; não demonstra que houve dano causado pela intervenção, nem que o consumidor não enfrentou dificuldades. Uma ação de monitoramento ou atendimento cordial pode ter impacto pequeno, enquanto descontos automáticos ou penalização de vendedores podem gerar custos ou efeitos injustificados.

Em junho, E030 no limiar de maximização do F1 sinalizou 627 dos 5.744 pedidos, incluindo 191 verdadeiros positivos e 436 falsos positivos. A precisão de 30,46%, frente à prevalência de 9,38%, correspondeu a um lift de 3,25. Os resultados mostram potencial de concentrar esforços de atendimento em pedidos com risco mais elevado, mas não demonstram eficácia causal das intervenções.

Sob uma hipótese simplificada de custo por intervenção C, benefício V por avaliação negativa evitada e eficácia q da intervenção entre pedidos que de outro modo seriam negativos, o benefício esperado seria TP × q × V − (TP + FP) × C. Os parâmetros econômicos e a eficácia da intervenção não estão disponíveis. Portanto, não há conclusão de rentabilidade, quantificação de avaliações efetivamente evitadas ou recomendação de ação punitiva automática. O número de intervenções por verdadeiro positivo, FP/TP e lift serão apresentados como medidas descritivas de esforço e concentração de risco.

A confirmação do benefício econômico exigiria uma avaliação prospectiva de intervenções, idealmente com comparação controlada e mensuração de custos, satisfação e efeitos adversos. Os achados são condicionais à população elegível do estudo.



