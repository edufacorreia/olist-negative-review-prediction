# Especificação experimental

**Projeto:** Predição de avaliações negativas em marketplace — Olist  
**Versão:** 1.0 — 15/12/2026  
**Estado:** protocolo em execução; avaliação final reservada.

## 1. Objetivo científico

Investigar em que medida informações individuais dos pedidos e informações históricas dos agentes de um marketplace, isoladamente e de forma combinada, contribuem para a predição de avaliações negativas dos consumidores.

A fase inicial investiga atributos individuais. A segunda fase, exploratória e formulada após a análise dos resultados iniciais, investiga atributos históricos e sua combinação com os individuais. Não deve ser apresentada como hipótese confirmatória previamente registrada.

## 2. Unidade, alvo e população

- Unidade: pedido (`order_id`).
- Instante de predição: entrega efetiva ao consumidor.
- Classe positiva: avaliação negativa (`review_score <= 2`); classe 0: demais notas válidas.
- Excluir pedidos não entregues, sem data efetiva de entrega, sem avaliação, com conflito de classes entre avaliações ou cuja primeira resposta não seja estritamente posterior à entrega.
- Consolidar avaliações concordantes no nível do pedido.
- População original: 99.441 pedidos; população elegível: 91.001 (8.585 negativos).
- A restrição temporal exclui desproporcionalmente avaliações negativas; os resultados são condicionais à população elegível e não generalizáveis automaticamente a todos os pedidos.

## 3. Particionamento temporal

| Partição | Entrega | Disponibilidade do rótulo | Pedidos |
|---|---|---|---:|
| Treino | Antes de 01/05/2018 | Última resposta antes de 01/05/2018 | 63.277 |
| Validação | 01/05 a 30/06/2018 | Última resposta antes de 01/07/2018 | 12.484 |
| Teste | A partir de 01/07/2018 | Rótulo retrospectivo | 13.745 |

Foram retidos 734 pedidos do treino e 761 da validação por indisponibilidade do rótulo no respectivo corte. Treino: 6.171 positivos; validação: 1.126 positivos. Não consultar a distribuição do teste para seleção.

## 4. Representações

| Família | Conteúdo | Preditores brutos |
|---|---|---:|
| A | Individuais, categorias por proporções monetárias | 108 |
| B | Históricos principais | 502 |
| C | A + B | 610 |
| C+ | C + vendedor × produto | 664 |

Na fase inicial também foi avaliada a representação por categoria principal (36 preditores). Os atributos individuais abrangem logística, comércio, pagamentos, produtos e geografia/vendedores.

Os históricos incluem vendedores, produtos, categorias, vendedor × categoria, rotas estaduais e marketplace; vendedor × produto é complementar. Histórico acumulado e janelas de 30/90 dias conforme grupo e métrica. Reputação de produtos e vendedor × produto restrita ao acumulado. Excluir o próprio pedido; usar eventos estritamente anteriores à predição. Consolidação reputacional dinâmica por respostas conhecidas, com conflitos separados e janela ancorada na última resposta conhecida. Suavização global temporal com m=20. Cadastros sem versionamento são assumidos estáticos.

Dos 652 atributos históricos candidatos, 556 foram retidos (502 principais e 54 complementares) após exclusão de constantes e duplicações exatas no treino. Não excluir automaticamente por correlação elevada. Não incluir estudo adicional de redução dimensional ou trade-off computacional no escopo.

## 5. Pré-processamento

- I1: mediana para atributos numéricos elegíveis; I2: mediana e indicadores de ausência; I3: ausências numéricas nativas para modelos compatíveis.
- Ajustar transformações exclusivamente no treino de cada ajuste ou fold.
- Categorias nominais: ausência explícita e one-hot com categorias desconhecidas ignoradas.
- Composição monetária: preservar proporções; composição inteiramente ausente representada por zeros e indicador específico.
- Regressão logística: padronizar numéricos elegíveis; preservar indicadores binários e proporções conforme implementação original.
- Árvores: sem padronização. Na ampliação, converter matrizes finais para float32 quando compatível.
- Não remover outliers automaticamente. Não aplicar balanceamento na primeira comparação A/B/C.

## 6. Experimentos da fase inicial

| ID | Modelo | Representação / estratégia |
|---|---|---|
| E001 | Dummy prior | Proporções, I1 |
| E002 | LR | Categoria principal, I1 |
| E003 | LR | Proporções, I1 |
| E004 | LR | Categoria principal, I2 |
| E005 | LR | Proporções, I2 |
| E006 | RF | Proporções, I1 |
| E007 | HistGradientBoosting | Proporções, I1 |
| E008 | HistGradientBoosting | Proporções, I3 |
| E009 | XGB | Proporções, I3 |
| E010 | RF | Categoria principal, I1 |
| E011 | RF | Proporções, I2 |
| E012 | XGB | Proporções, I1 |
| E013 | LR | E003 com class_weight balanced |
| E014 | RF | E006 com class_weight balanced |
| E015 | RF | E011 com class_weight balanced |
| E016 | XGB | E012 com scale_pos_weight = n0/n1 |
| E017 | RF | E011 com RandomOverSampler |
| E018 | XGB | E012 com RandomOverSampler |
| E019 | RF | Otimização temporal, I2 |
| E020 | XGB | Otimização temporal, I1 |

RandomOverSampler: razão minoritária/majoritária 0,5, somente no treino após pré-processamento. Sem SMOTE.

### 6.1. Configurações de referência

Semente 42. Parâmetros não explicitados seguem os defaults da versão instalada; registrar versões e `get_params()` para reprodução.

- LR: `max_iter=2000`, `random_state=42`.
- RF E006/E010/E011: `n_estimators=200`, `min_samples_leaf=5`, `random_state=42`, `n_jobs=-1`.
- HistGradientBoosting: `random_state=42`.
- XGB E009/E012: `n_estimators=200`, `max_depth=4`, `learning_rate=0.05`, `random_state=42`, `n_jobs=4`, `eval_metric=logloss`.
- E019: RF, 200 árvores, profundidade 10, folha mínima 20, `max_features=0.5`, I2.
- E020: XGB, 100 árvores, profundidade 4, taxa 0,05, `min_child_weight=1`, `subsample=0.7`, `colsample_bytree=0.7`, `reg_lambda=10`, I1; demais parâmetros conforme referência XGB.

### 6.2. Otimização temporal

Três folds expansivos: fevereiro, março e abril de 2018. Treino anterior ao início do mês e rótulos disponíveis nesse corte; validação no mês e rótulos disponíveis antes do mês seguinte. Vinte configurações aleatórias por algoritmo, além de E006, E011 e E012 como referências: 129 ajustes internos e dois ajustes externos. Seleção por AP média não ponderada entre folds; desempate por menor desvio-padrão.

RF: árvores {200,400}, profundidade {10,20,None}, folha mínima {2,5,10,20}, max_features {sqrt,0.3,0.5}, imputação {I1,I2}. XGB: árvores {100,200,400}, profundidade {3,4,6}, taxa {0.03,0.05,0.1}, min_child_weight {1,5,10}, subsample e colsample_bytree {0.7,0.85,1}, reg_lambda {1,5,10}, I1.

### 6.3. Contribuição dos atributos individuais

Modelos E011 e E020 fixos. Inclusão incremental: comércio, pagamentos, produtos/categorias, geografia/vendedores e logística. Complementarmente, retirar um grupo por vez da representação completa. Comparar AP na validação; não interpretar como efeito causal.

## 7. Ampliação histórica

| Modelo | A | B | C | Imputação |
|---|---|---|---|---|
| LR | E003 | E021 | E024 | I1 |
| RF | E011 | E022 | E025 | I2 |
| XGB | E020 | E023 | E026 | I1 |

Preservar hiperparâmetros, população, alvo e partições. Não realizar nova busca extensa na primeira rodada. A alteração de dimensionalidade modifica o número efetivo de atributos candidatos por divisão do RF com max_features=sqrt; a comparação é entre pipelines, não um efeito isolado de cada atributo. A precisão numérica float32 também pode produzir pequenas diferenças.

Após a comparação principal, investigar o grupo complementar vendedor × produto e a contribuição dos grupos históricos. Configurações e IDs adicionais deverão ser registrados antes de sua execução. Não usar o teste para essas escolhas.

## 8. Métricas e critérios

- Primária: Average Precision (AP), calculada sobre probabilidades da classe positiva.
- Secundárias: ROC-AUC, Brier, precision, recall, F1, MCC, acurácia e matriz de confusão.
- Limiar 0,5 apenas descritivo nesta etapa; não confundir aumento de recall nesse limiar com melhoria de ranking.
- Priorização retrospectiva: top 5%, 10% e 20% por risco, com precision, recall e lift em relação à prevalência. Não equivale a uma política operacional prospectiva sem definir janelas de decisão.
- Comparar A/B/C por modelo e reportar diferenças absolutas e relativas de AP. Não declarar significância estatística sem procedimento apropriado.

## 9. Avaliação final (pendente)

Selecionar candidatos e definir calibração, limiares e política de ajuste final antes de abrir o teste. A política de refit e o procedimento específico de calibração ainda não foram definidos.

Durante o teste, atualizar continuamente os históricos com eventos já disponíveis antes de cada predição, inclusive respostas de pedidos anteriores do próprio período. Manter modelo, transformações, calibração e limiares congelados. Não usar respostas futuras, nem o próprio pedido no histórico. Reconstruir os históricos do teste com o mesmo esquema e seleção de colunas aprendida no treino. Realizar auditoria temporal adicional antes da avaliação. Não selecionar modelos pelo teste.

## 10. Reprodução e artefatos

Raiz local: `/home/eduardo/mestrado/artigo/projeto-integrador`.

- Notebook 01: auditoria; 02: integração e atributos individuais; 03: experimentos iniciais; 04: históricos; 05: experimentos históricos; 06: calibração e avaliação final.
- `data/processed/base_analitica_proporcoes.parquet`, `base_analitica_categoria_principal.parquet`, `metadados_temporais.parquet`.
- `data/processed/atributos_historicos/integracao_treino_validacao/`: históricos principais, complementares, base enriquecida, auditoria e correlações.
- `data/processed/checkpoints/`: resultados intermediários, probabilidades e metadados de execução conforme notebook.
- `docs/decisoes_metodologicas.md`, `docs/dicionario_atributos.md`, `docs/dicionario_atributos_historicos.csv`.

Executar sequencialmente em CPU; liberar matrizes e modelos intermediários; salvar checkpoints após cada treinamento. Checkpoints da ampliação não substituem modelos ajustados finais. Registrar versões de Python e bibliotecas, parâmetros efetivos, sementes, tempos e identificadores dos dados. Hardware local: Acer Aspire F5-573G, i5-7200U, 8 GB RAM. Fechar notebooks e navegador quando houver pressão de memória.

## 11. Estado em 15/12/2026

Notebooks 01–04 concluídos; família A concluída; família B concluída; família C em execução. AP de referência: E003 0,19948; E011 0,21441; E020 0,21037. AP histórica: E021 0,19478; E022 0,16426; E023 0,19726. Resultados C, investigação complementar, calibração e teste pendentes. Encerramento experimental previsto para 17/12/2026.

Este documento consolida o protocolo discutido até esta data. As configurações efetivas dos notebooks e os registros de execução prevalecem em caso de divergência; atualizar a especificação após decisões adicionais, sem reclassificar análises exploratórias como pré-planejadas.
