
import time

from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def main():
    spark = (
        SparkSession.builder
        .appName("SparkMonitoringLab")
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.sql.adaptive.enabled", "false")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    try:
        # Generate synthetic data with eight partitions
        df = spark.range(
            start=0,
            end=100_000,
            numPartitions=8,
        )

        print(f"Spark master: {spark.sparkContext.master}")
        print(f"Input partitions: {df.rdd.getNumPartitions()}")

        # Generate synthetic institutions and amounts
        df_transactions = (
            df.withColumn("institution", F.col("id") % 10)
            .withColumn("amount", (F.col("id") % 1000) + 1)
        )

        # Aggregate transactions by institution
        df_result = (
            df_transactions
            .groupBy("institution")
            .agg(
                F.sum("amount").alias("total_amount"),
                F.count("*").alias("total_transactions"),
            )
        )

        df_result.show(truncate=False)

        print("\nMonitoring lab completed.")
        print("Spark UI available at port 4040.")
        print("Keeping application alive for 600 seconds.")

        time.sleep(600)

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
