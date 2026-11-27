# Open Finance Data Engineering Lab

## Objetivo

Laboratório prático de engenharia de dados com foco em Open Finance,
processamento distribuído, streaming, infraestrutura e automação.

## Tecnologias

| Tecnologia | Versão | Status |
|---|---|---|
| WSL 2 | Ubuntu 22.04.5 LTS | Validado |
| Python | 3.11.18 | Validado |
| Java | 17.0.18 | Validado |
| PySpark | 3.5.3 | Validado |
| Conda | 26.1.1 | Validado |
| Docker | 28.4.0 | Validado |
| Docker Compose | 2.39.2 | Instalado |
| Git | 2.34.1 | Instalado |
| Terraform | 1.13.2 | Instalado |
| Spark Standalone | - | Planejado |
| Kubernetes | - | Planejado |
| Kafka | - | Planejado |
| Spark Structured Streaming | - | Planejado |
| MinIO | - | Planejado |
| GitHub Actions | - | Planejado |

## Restrições

- Ambiente exclusivamente local.
- Nenhum recurso provisionado na AWS.
- Dados integralmente fictícios.
- Baixo consumo de CPU e memória.
- Preservação dos ambientes existentes.
- Encerramento dos serviços após cada prática.

## Estrutura do projeto

```text
open-finance-data-engineering-lab/
├── data/
│   ├── input/
│   │   └── transactions.csv
│   └── output/
│       ├── trusted/
│       └── refined/
├── docker/
│   ├── alpine-lab/
│   │   ├── .dockerignore
│   │   ├── Dockerfile
│   │   └── pipeline.sh
│   └── pyspark-lab/
│       ├── .dockerignore
│       ├── Dockerfile
│       └── requirements.txt
├── docs/
│   └── DAY_01_2026-11-25.md
├── src/
│   ├── open_finance_etl.py
│   ├── spark_smoke_test.py
│   └── validate_etl.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Ativar o ambiente

```bash
conda activate open-finance-lab
```

## Executar o Smoke Test

```bash
spark-submit \
    --master local[2] \
    --driver-memory 1g \
    src/spark_smoke_test.py
```

## Spark UI

http://localhost:4040

Disponível enquanto a aplicação Spark estiver ativa.

## Imagens Docker

| Imagem | Status |
|---|---|
| open-finance-lab:alpine-v1 | Criada |
| open-finance-lab:alpine-v2 | Criada |
| open-finance-lab:pyspark-v1 | Criada |
| open-finance-lab:pyspark-v2 | Criada |
| open-finance-lab:pyspark-v3 | Criada |

## Recursos Docker

- Network: open-finance-lab-network.
- Volume: open-finance-lab-data.

## Pipeline Open Finance

- Fonte: data/input/transactions.csv.
- Processamento: src/open_finance_etl.py.
- Validação: src/validate_etl.py.
- Camada Trusted: formato Parquet.
- Camada Refined: formato Parquet.

## Cronograma inicial

| Data | Conteúdo | Status |
|---|---|---|
| 25/11/2026 | AWS, Spark e FinOps | Concluído |
| 26/11/2026 | Docker e PySpark | Prática concluída |
| 27/11/2026 | Docker Compose e Spark Standalone | Em andamento |
| 30/11/2026 | Kubernetes | Planejado |
| 01/12/2026 | Kafka e Streaming | Planejado |
| 02/12/2026 | Terraform e CI/CD | Planejado |

O cronograma poderá ser ajustado conforme a evolução
do aprendizado.

## Versionamento

Git instalado.
Repositório local ainda não inicializado.

## Histórico

Consulte a pasta docs para acompanhar os registros
de cada dia de treinamento.