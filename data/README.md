# Dados

O projeto utiliza o [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), contendo registros anonimizados de comércio eletrônico no Brasil entre 2016 e 2018.

Os arquivos originais e processados não são versionados neste repositório. A licença e as condições de uso dos dados são as informadas na página original do Kaggle (CC BY-NC-SA 4.0).

## Obtenção

A partir da raiz do repositório, com o ambiente Python preparado:

```bash
python scripts/download_data.py
```

Caso o download automatizado não esteja disponível, obtenha o dataset pela página original e extraia os CSVs diretamente em `data/raw/`, mantendo seus nomes originais.

## Arquivos de origem

| Arquivo | Utilizado no estudo |
|---|---|
| olist_orders_dataset.csv | Sim |
| olist_order_items_dataset.csv | Sim |
| olist_order_reviews_dataset.csv | Sim |
| olist_customers_dataset.csv | Sim |
| olist_order_payments_dataset.csv | Sim |
| olist_products_dataset.csv | Sim |
| olist_sellers_dataset.csv | Sim |
| olist_geolocation_dataset.csv | Não |
| product_category_name_translation.csv | Não integra as sete tabelas usadas |

A base de referência contém 99.441 pedidos originais. O notebook 01 documenta a auditoria e os critérios para identificação dos 91.001 pedidos elegíveis.

## Verificação de identidade dos arquivos

O arquivo versionado `sha256_originais.txt` registra as somas SHA-256 dos nove CSVs da base utilizada no estudo, sem redistribuir seus conteúdos. Após obter os dados, a partir da raiz do repositório:

```bash
(cd data/raw && sha256sum -c ../sha256_originais.txt)
```

Se houver divergência, investigue a versão ou a integridade da base antes de reproduzir os experimentos.

## Organização local

- `raw/`: arquivos originais, preservados sem alteração.
- `processed/`: bases analíticas, metadados, históricos e checkpoints derivados pelos notebooks.

O script de obtenção registra em `raw/manifest.json` a origem, os nomes e tamanhos dos arquivos. As verificações de integridade e de população são realizadas nos notebooks.

Para reprodução integral, consulte [Reprodutibilidade](../docs/reprodutibilidade.md).
