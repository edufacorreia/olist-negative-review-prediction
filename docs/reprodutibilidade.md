# Reprodutibilidade

Este documento descreve a consulta aos resultados originais e a reprodução experimental do estudo de predição de avaliações negativas na entrega de pedidos.

## 1. Escopo

O repositório preserva os seis notebooks principais, seus outputs registrados, os resultados consolidados e as decisões metodológicas. Os dados brutos, os dados intermediários, os modelos serializados, os checkpoints e as previsões por pedido são gerados localmente e não integram a publicação.

A revisão editorial e a adaptação dos caminhos dos notebooks preservaram a ordem das células, os códigos de cálculo (exceto resolução de caminhos), os outputs e os parâmetros experimentais registrados. Uma célula de visualização permite gerar a figura a partir dos CSVs publicados.

As verificações de integridade da revisão editorial foram concluídas no ambiente original. A execução integral a partir de um clone limpo, após essa adaptação, não foi realizada. As instruções a seguir definem o procedimento previsto para reprodução, não uma certificação de execução em outro ambiente.

## 2. Ambiente computacional

| Componente | Ambiente de referência |
|---|---|
| Sistema operacional | Ubuntu 24.04 LTS (Linux x86_64) |
| Python | 3.12.3 |
| CPU | Intel Core i5-7200U (2 núcleos, 4 threads) |
| Memória RAM | 8 GB |
| Processamento | CPU |
| Semente de referência | 42 |

O arquivo `requirements-lock.txt` registra as versões instaladas no ambiente experimental. A verificação das dependências nesse ambiente não apresentou conflitos e o resultado de `pip freeze` coincidiu com o arquivo congelado. O arquivo `requirements.txt` relaciona dependências principais.

O ambiente congelado inclui uma dependência NVIDIA associada ao pacote XGBoost instalado. Isso não indica utilização de GPU pelos experimentos.

## 3. Reprodução a partir dos resultados consolidados

A consulta dos CSVs não exige os dados originais nem os modelos treinados.

| Arquivo em `outputs/resultados/` | Conteúdo |
|---|---|
| `notebook05/metricas_30.csv` | Métricas dos 30 experimentos principais na validação |
| `notebook06/metricas_teste.csv` | Métricas da avaliação final |
| `notebook06/ic_AP_teste.csv` | Intervalos de confiança individuais de AP |
| `notebook06/ganhos_pareados_teste.csv` | Diferenças absolutas e ganhos relativos de AP, com intervalos |
| `notebook06/bootstrap_AP_teste.csv` | Réplicas de AP por modelo do bootstrap temporal |
| `notebook06/limiares_teste.csv` | Avaliação dos limiares fixos |
| `notebook06/priorizacao_top_k_teste.csv` | Avaliação retrospectiva sob diferentes capacidades |
| `notebook06/comparacao_validacao_teste.csv` | Desempenho na validação e no teste |
| `notebook06/manifesto_avaliacao_final.json` | Registro da conclusão da avaliação final |

Para conferir o resultado principal, a partir da raiz do projeto e de um ambiente com Pandas:

```bash
python - <<'PY'
import pandas as pd

p = "outputs/resultados/notebook06/"
metricas = pd.read_csv(p + "metricas_teste.csv", index_col=0)
ganhos = pd.read_csv(p + "ganhos_pareados_teste.csv")

print(metricas[["AP", "ROC_AUC"]])
print(ganhos.loc[
    (ganhos["referencia"] == "E020") &
    (ganhos["novo"] == "E026"),
    ["melhoria_pct", "IC95_melhoria_inf", "IC95_melhoria_sup"]
])
PY
```

O notebook 06, subseção 8.5, contém o código independente para gerar a figura de ganhos relativos a partir dos resultados consolidados.

Essa modalidade possibilita verificar os valores reportados e reconstruir a figura; não equivale a reproduzir o treinamento dos classificadores.

## 4. Reprodução experimental integral

### 4.1. Instalação

A partir da raiz de um clone limpo do repositório, com Python 3.12.3 disponível:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip check
```

Em sistemas diferentes do ambiente de referência, a instalação do arquivo congelado pode não ser compatível. O arquivo de dependências principais pode ser utilizado como alternativa, mas versões diferentes devem ser registradas e podem gerar diferenças nos resultados.

### 4.2. Dados

```bash
python scripts/download_data.py
```

Os arquivos originais são obtidos do Kaggle e disponibilizados em `data/raw/`. O script registra um manifesto local com nomes e tamanhos dos arquivos. Confira os hashes dos CSVs com `(cd data/raw && sha256sum -c ../sha256_originais.txt)`. Consulte [orientações sobre os dados](../data/README.md).

### 4.3. Ordem dos notebooks

Abra o projeto no VS Code ou inicie o JupyterLab na raiz:

```bash
python -m jupyter lab
```

Selecione o kernel Python do ambiente `.venv`. Execute os notebooks em ordem numérica, mantendo a sequência original das células de cada notebook e verificando suas validações antes de avançar.

| Notebook | Etapa | Artefatos principais |
|---|---|---|
| 01_auditoria_dados.ipynb | Integridade, elegibilidade e alvo | Diagnóstico e população de referência |
| 02_integracao_eng_atributos.ipynb | Atributos individuais | Bases analíticas alternativas e metadados temporais |
| 03_preparacao_experimental.ipynb | Partições, pré-processamento, classificadores iniciais, balanceamento e otimização | Resultados e checkpoints da fase inicial |
| 04_engenharia_atributos_historicos.ipynb | Históricos operacionais e reputacionais e auditoria estrutural | Bases históricas e grupos principal e complementar |
| 05_experimentos_com_atributos_historicos.ipynb | Comparações A/B/C/C+, ensembles e investigação incremental | Métricas e escores de validação consolidados |
| 06_selecao_calibracao_avaliacao_final.ipynb | Seleção, calibração, congelamento, inferência e avaliação final | Métricas, previsões locais, intervalos e resultados operacionais |

Os diretórios em `data/processed/` são dependências geradas ao longo da execução. Não é necessário transferir checkpoints da máquina original para uma reprodução integral. Em um clone limpo, os checkpoints são produzidos pelos notebooks precedentes. Algumas células de recuperação verificam compatibilidade com artefatos persistidos; não se devem ignorar falhas de assinatura ou de alinhamento. Caso ocorram, investigue os arquivos de entrada e regenere os artefatos dependentes na ordem experimental. Checkpoints originais podem incluir metadados de persistência específicos do ambiente.

A execução integral envolve 30 experimentos principais e 129 ajustes internos de otimização, além de agregações históricas e bootstrap. Pode exigir tempo e memória consideráveis; não se assume uma duração fixa.

A população de teste é mantida reservada durante a fase exploratória. Os históricos são construídos com disponibilidade temporal e o protocolo de avaliação final é congelado antes da consulta dos rótulos de teste. A reprodução não deve usar os resultados finais para selecionar novos modelos.

### 4.4. Resultados da nova execução

Os notebooks persistem artefatos intermediários e resultados de avaliação em `data/processed/`, inclusive os diretórios de checkpoints específicos dos notebooks 05 e 06. Os arquivos versionados em `outputs/resultados/` são a referência do estudo original. Compare os novos resultados com essas referências antes de copiar ou substituir qualquer arquivo.

A figura da subseção 8.5 utiliza intencionalmente os resultados consolidados publicados. Para visualizar uma nova execução, utilize uma cópia separada dos CSVs recém-gerados e altere apenas o caminho de entrada da figura, sem sobrescrever as referências originais.

## 5. Valores de referência

### 5.1. População e dimensionalidade

| Indicador | Valor esperado |
|---|---:|
| Pedidos originais | 99.441 |
| População elegível | 91.001 |
| Classe positiva (avaliação negativa) na população elegível | 8.585 |
| Treinamento | 63.277 |
| Validação | 12.484 |
| Teste | 13.745 |
| Avaliações negativas no teste | 1.130 |
| Família A | 108 atributos brutos |
| Família B | 502 atributos brutos |
| Família C | 610 atributos brutos |
| Família C+ | 664 atributos brutos |

Partições por data de entrega: treino antes de 01/05/2018; validação entre maio e junho de 2018; teste a partir de 01/07/2018. Treino e validação incorporam a restrição de disponibilidade da última resposta observada antes do fim da respectiva partição.

### 5.2. Avaliação final

| Experimento | Família | AP validação | AP teste |
|---|---|---:|---:|
| E001 (Dummy) | — | 0,090195 | 0,082212 |
| E011 (Random Forest) | A | 0,214409 | 0,181922 |
| E020 (XGBoost) | A | 0,210373 | 0,188489 |
| E023 (XGBoost) | B | 0,197260 | 0,158262 |
| E026 (XGBoost) | C | 0,236128 | 0,203915 |
| E030 (XGBoost) | C+ | 0,237018 | 0,200385 |

- C × A: ganho relativo de AP de 8,18% (IC 95%: 2,25% a 13,78%).
- C+ × C: redução relativa de AP de 1,73% (IC 95%: −3,93% a 0,84%).
- E030, top 5%: 688 pedidos priorizados, 207 verdadeiros positivos, 481 falsos positivos, precisão de 30,09% e lift de 3,66.
- Bootstrap: 1.000 reamostragens de blocos móveis de sete dias, pareadas entre modelos e semente 42.

As verificações estruturais (quantidades, identificadores, pertencimento a partições) devem coincidir. Para métricas e resultados em ponto flutuante, compare os valores com as tolerâncias numéricas documentadas nos notebooks e registre eventuais divergências. A equivalência numérica entre plataformas e versões diferentes não é garantida.

## 6. Rastreabilidade científica

- [Especificação de pesquisa](especificacao_pesquisa.md): definição do problema.
- [Especificação experimental](especificacao_experimento.md): planejamento dos experimentos.
- [Decisões metodológicas](decisoes_metodologicas.md): critérios e escolhas da investigação.
- [Dicionário de atributos](dicionario_atributos.md): preditores individuais.
- [Dicionário de atributos históricos](dicionario_atributos_historicos.csv): atributos, grupos e auditorias históricas.
- [Artigo](../artigo/artigo.pdf): metodologia, resultados, discussão e limitações.

A avaliação de teste é condicionada aos modelos ajustados e à população elegível definida retrospectivamente. Os intervalos de confiança não incluem a variabilidade de retreinamento nem correções para comparações múltiplas. As métricas operacionais são retrospectivas e não medem o efeito causal de uma intervenção.
