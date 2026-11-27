from decimal import Decimal

from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def main():
    spark = (
        SparkSession.builder
        .appName("OpenFinanceValidation")
        .master("local[2]")
        .config("spark.sql.shuffle.partitions", "4")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    try:
        df_trusted = spark.read.parquet(
            "/data/output/trusted"
        )

        df_refined = spark.read.parquet(
            "/data/output/refined"
        )

        print("\nTrusted schema:")
        df_trusted.printSchema()

        print("\nTrusted records:")
        df_trusted.show(truncate=False)

        print("\nRefined schema:")
        df_refined.printSchema()

        print("\nRefined records:")
        df_refined.orderBy(
            F.desc("total_amount")
        ).show(truncate=False)

        trusted_count = df_trusted.count()
        refined_count = df_refined.count()

        approved_count = df_trusted.filter(
            F.col("status") == "APPROVED"
        ).count()

        rejected_count = df_trusted.filter(
            F.col("status") == "REJECTED"
        ).count()

        metrics = df_refined.agg(
            F.sum("total_amount").alias("amount"),
            F.sum("total_transactions").alias("transactions"),
        ).first()

        assert trusted_count == 10, "Invalid trusted count"
        assert refined_count == 3, "Invalid refined count"
        assert approved_count == 8, "Invalid approved count"
        assert rejected_count == 2, "Invalid rejected count"
        assert metrics["amount"] == Decimal("2270.00"), "Invalid amount"
        assert metrics["transactions"] == 8, "Invalid transaction count"

        expected = {
            "Banco A": (Decimal("700.00"), 3),
            "Banco B": (Decimal("550.00"), 2),
            "Banco C": (Decimal("1020.00"), 3),
        }

        actual = {
            row["institution"]: (
                row["total_amount"],
                row["total_transactions"],
            )
            for row in df_refined.collect()
        }

        assert actual == expected, "Invalid institution totals"

        print("\nAll 7 validation tests passed.")

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
