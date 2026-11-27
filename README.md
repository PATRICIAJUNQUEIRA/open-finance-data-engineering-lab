# Open Finance Data Engineering Lab

## Visão geral

Projeto de engenharia de dados voltado ao processamento
de dados financeiros fictícios no contexto de Open Finance.

A solução utiliza Python, PySpark, Docker e Docker Compose
para implementar pipelines de dados, validações de qualidade,
processamento analítico e ambientes reproduzíveis.

## Arquitetura

```text
CSV Input
    |
    v
PySpark ETL
    |
    v
Data Quality Validation
    |
    v
Trusted Layer (Parquet)
    |
    v
Aggregation
    |
    v
Refined Layer (Parquet)
```

## Tecnologias

| Tecnologia | Versão |
|---|---|
| WSL 2 | Ubuntu 22.04.5 LTS |
| Python | 3.11.18 |
| Java | 17.0.18 |
| PySpark | 3.5.3 |
| Conda | 26.1.1 |
| Docker | 28.4.0 |
| Docker Compose | 2.39.2 |
| Git | 2.34.1 |

## Estrutura do projeto

```text
open-finance-data-engineering-lab/
├── data/
│   └── input/
│       └── transactions.csv
├── docker/
│   ├── alpine-lab/
│   │   ├── .dockerignore
│   │   ├── Dockerfile
│   │   └── pipeline.sh
│   └── pyspark-lab/
│       ├── .dockerignore
│       ├── Dockerfile
│       └── requirements.txt
├── src/
│   ├── open_finance_etl.py
│   ├── spark_smoke_test.py
│   └── validate_etl.py
├── .gitignore
├── compose.yaml
├── README.md
└── requirements.txt
```

Os dados processados são gerados em `data/output/`
e não são versionados.

## Configuração do ambiente local

Pré-requisitos:

- Python 3.11
- Java 17
- Conda
- Docker
- Docker Compose
- Git

Criar e configurar o ambiente Python:

```bash
conda create -n open-finance-lab python=3.11.18 -y

conda activate open-finance-lab

pip install -r requirements.txt
```

## Spark Smoke Test

Validar o ambiente PySpark:

```bash
spark-submit \
    --master local[2] \
    --driver-memory 1g \
    src/spark_smoke_test.py
```

A Spark UI estará disponível durante a execução:

http://localhost:4040

## Pipeline Open Finance

| Componente | Implementação |
|---|---|
| Fonte de dados | data/input/transactions.csv |
| Processamento | src/open_finance_etl.py |
| Validação | src/validate_etl.py |
| Camada Trusted | Parquet |
| Camada Refined | Parquet |

### Qualidade dos dados

- Schema explícito.
- Validação de tipos de dados.
- Validação de identificadores.
- Verificação de registros duplicados.
- Validação de datas.
- Validação de valores financeiros.
- Validação de status das transações.
- Validação dos resultados agregados.

### Camadas de processamento

**Trusted**

Dados estruturados e submetidos às regras de
qualidade definidas pelo pipeline.

**Refined**

Dados agregados por instituição financeira,
considerando as transações aprovadas.

## Imagens Docker

| Imagem | Finalidade |
|---|---|
| open-finance-lab:alpine-v3 | Simulação de pipelines e serviços |
| open-finance-lab:pyspark-v3 | Ambiente de processamento PySpark |

Construir a imagem PySpark:

```bash
docker build \
    -t open-finance-lab:pyspark-v3 \
    docker/pyspark-lab
```

## Docker Compose

Ambiente de múltiplos containers com reutilização de
imagens, comunicação por rede interna, verificações
de disponibilidade e dependências entre serviços.

### Construir a imagem

```bash
docker compose build pipeline-a
```

### Iniciar os serviços

```bash
docker compose up -d
```

### Monitorar os serviços

```bash
docker compose ps -a

docker compose logs
```

### Encerrar os serviços

```bash
docker compose down
```

### Configuração de recursos

| Serviço | CPU | Limite de memória |
|---|---:|---:|
| pipeline-a | 0.25 | 128 MiB |
| pipeline-b | 0.25 | 128 MiB |

### Funcionalidades

- Reutilização de imagens Docker.
- Comunicação por DNS interno.
- Healthcheck.
- Dependências condicionais entre serviços.
- Limitação de CPU e memória.
- Reutilização de configurações YAML.
- Isolamento de ambientes.

## Segurança e custos

- Dados integralmente fictícios.
- Execução em ambiente local.
- Nenhuma infraestrutura AWS provisionada.
- Limitação de recursos computacionais.
- Isolamento dos serviços por projeto.
- Credenciais não versionadas.

