
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import (
    StructType,
    StructField,
    IntegerType,
    StringType,
    DecimalType,
    DateType,
)


def main():
    spark = (
        SparkSession.builder
        .appName("OpenFinanceETL")
        .master("local[2]")
        .config("spark.sql.shuffle.partitions", "4")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    try:
        input_path = "/data/input/transactions.csv"
        trusted_path = "/data/output/trusted"
        refined_path = "/data/output/refined"

        # Define an explicit input schema
        schema = StructType([
            StructField("transaction_id", IntegerType(), True),
            StructField("institution", StringType(), True),
            StructField("amount", DecimalType(18, 2), True),
            StructField("status", StringType(), True),
            StructField("transaction_date", DateType(), True),
        ])

        # EXTRACT
        print("\nStarting extraction...")

        df_raw = (
            spark.read
            .option("header", "true")
            .option("mode", "FAILFAST")
            .option("enforceSchema", "false")
            .option("dateFormat", "yyyy-MM-dd")
            .schema(schema)
            .csv(input_path)
        )

        raw_count = df_raw.count()

        print(f"Raw records: {raw_count}")

        df_raw.printSchema()
        df_raw.show(truncate=False)

        # DATA QUALITY
        print("\nStarting data quality validation...")

        valid_condition = (
            F.col("transaction_id").isNotNull()
            & (F.col("transaction_id") > 0)
            & F.col("institution").isNotNull()
            & (F.length(F.trim(F.col("institution"))) > 0)
            & F.col("amount").isNotNull()
            & (F.col("amount") > 0)
            & F.col("status").isin("APPROVED", "REJECTED")
            & F.col("transaction_date").isNotNull()
        )

        df_trusted = df_raw.filter(valid_condition)

        trusted_count = df_trusted.count()
        invalid_count = raw_count - trusted_count

        duplicate_count = (
            df_trusted
            .groupBy("transaction_id")
            .count()
            .filter(F.col("count") > 1)
            .count()
        )

        print(f"Valid records: {trusted_count}")
        print(f"Invalid records: {invalid_count}")
        print(f"Duplicated IDs: {duplicate_count}")

        if invalid_count > 0 or duplicate_count > 0:
            raise ValueError("Data quality validation failed.")

        # TRANSFORM
        print("\nStarting transformation...")

        df_approved = df_trusted.filter(
            F.col("status") == "APPROVED"
        )

        df_refined = (
            df_approved
            .groupBy("institution")
            .agg(
                F.sum("amount").alias("total_amount"),
                F.count("*").alias("total_transactions"),
            )
        )

        print("\nRefined transactions:")

        df_refined.orderBy(
            F.desc("total_amount")
        ).show(truncate=False)

        # LOAD
        print("\nStarting data persistence...")

        df_trusted.write.mode("overwrite").parquet(
            trusted_path
        )

        df_refined.write.mode("overwrite").parquet(
            refined_path
        )

        # AUDIT
        print("\nPipeline metrics:")

        df_refined.agg(
            F.sum("total_amount").alias("approved_amount"),
            F.sum("total_transactions").alias(
                "approved_transactions"
            ),
        ).show()

        print(f"Trusted records: {trusted_count}")
        print(f"Refined records: {df_refined.count()}")

        print("\nPipeline completed successfully.")

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
