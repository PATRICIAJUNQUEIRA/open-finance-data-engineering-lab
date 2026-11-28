
# Open Finance Data Engineering Lab

## Visão geral

Pipeline de engenharia de dados para processamento de dados
financeiros fictícios utilizando PySpark, Docker e Spark Standalone.

## Stack tecnológica

- Python 3.11
- PySpark 3.5.3
- Java 17
- Docker
- Docker Compose
- Spark Standalone
- Parquet
- Git

## Arquitetura de dados

```text
CSV (Raw)
    |
    v
PySpark ETL
    |
    v
Data Quality
    |
    v
Trusted (Parquet)
    |
    v
Aggregation
    |
    v
Refined (Parquet)
```

## Arquitetura Spark

```text
Spark Cluster
├── Master
├── Worker 1
│   └── Executor
├── Worker 2
│   └── Executor
└── Driver
```

## Estrutura do projeto

```text
open-finance-data-engineering-lab/
├── data/
│   └── input/
│       └── transactions.csv
├── docker/
│   ├── alpine-lab/
│   └── pyspark-lab/
├── src/
│   ├── open_finance_etl.py
│   ├── validate_etl.py
│   ├── spark_smoke_test.py
│   └── spark_monitoring_lab.py
├── compose.yaml
├── compose.spark.yaml
├── requirements.txt
├── .gitignore
└── README.md
```

## Docker Images

```bash
docker compose build pipeline-a

docker build \
  -t open-finance-lab:pyspark-v3 \
  docker/pyspark-lab
```

## Docker Compose

```bash
docker compose up -d

docker compose ps

docker compose down
```

## Spark Standalone

### Recursos

| Serviço | CPU | Limite de memória |
|---|---:|---:|
| Master | 0.5 | 1 GiB |
| Worker 1 | 1 | 2 GiB |
| Worker 2 | 1 | 2 GiB |
| Driver | 1 | 2 GiB |
| Total | 3.5 | 7 GiB |

Cada Worker disponibiliza um core e 1 GiB para Executors.

### Inicialização

```bash
mkdir -p data/output

docker compose -f compose.spark.yaml up -d
```

### Execução do ETL

```bash
docker compose -f compose.spark.yaml exec spark-driver \
  spark-submit \
  --master spark://spark-master:7077 \
  --deploy-mode client \
  --driver-memory 1g \
  --executor-memory 1g \
  --executor-cores 1 \
  --total-executor-cores 2 \
  --conf spark.driver.host=spark-driver \
  --conf spark.driver.bindAddress=0.0.0.0 \
  /app/src/open_finance_etl.py
```

### Validação e monitoramento

Utilizar o mesmo comando spark-submit, substituindo
o script de execução por:

- `validate_etl.py`: validação dos dados.
- `spark_monitoring_lab.py`: monitoramento distribuído.

### Interfaces

| Interface | URL |
|---|---|
| Spark Master | http://localhost:8080 |
| Spark Worker 1 | http://localhost:8081 |
| Spark Worker 2 | http://localhost:8082 |
| Spark Application | http://localhost:4040 |

A Spark Application UI permanece disponível durante
a execução da aplicação.

### Monitoramento dos containers

```bash
docker compose -f compose.spark.yaml ps -a

docker compose -f compose.spark.yaml logs
```

### Encerramento

```bash
docker compose -f compose.spark.yaml down
```

## Armazenamento

| Camada | Diretório | Formato |
|---|---|---|
| Raw | data/input/ | CSV |
| Trusted | data/output/trusted/ | Parquet |
| Refined | data/output/refined/ | Parquet |

O ETL utiliza modo overwrite nas camadas Trusted e Refined.

## Segurança

- Dados integralmente fictícios.
- Infraestrutura exclusivamente local.
- Containers PySpark com usuário não root.
- Dados de entrada protegidos contra escrita.
- Interfaces web restritas ao localhost.
- Limitação de CPU e memória.
- Dados processados e credenciais não versionados.
