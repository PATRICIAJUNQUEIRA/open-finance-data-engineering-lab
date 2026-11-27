from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# Initialize Spark with limited local resources
spark = (
    SparkSession.builder
    .appName("OpenFinanceSmokeTest")
    .master("local[2]")
    .config("spark.sql.shuffle.partitions", "4")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("WARN")

try:
    # Create synthetic financial transactions
    transactions = [
        (1, "Banco A", 150.00, "APPROVED"),
        (2, "Banco B", 250.00, "APPROVED"),
        (3, "Banco A", 100.00, "REJECTED"),
        (4, "Banco C", 500.00, "APPROVED"),
        (5, "Banco B", 300.00, "APPROVED"),
        (6, "Banco A", 200.00, "APPROVED"),
    ]

    columns = [
        "transaction_id",
        "institution",
        "amount",
        "status",
    ]

    df = spark.createDataFrame(transactions, columns)

    print("\nOriginal transactions:")
    df.show()

    # Filter approved transactions
    df_approved = df.filter(
        F.col("status") == "APPROVED"
    )

    # Aggregate transactions by institution
    df_summary = (
        df_approved
        .groupBy("institution")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("total_transactions"),
        )
        .orderBy(F.desc("total_amount"))
    )

    print("\nApproved transactions by institution:")
    df_summary.show()

    print(f"\nSpark version: {spark.version}")
    print(f"Spark master: {spark.sparkContext.master}")
    print(f"Spark UI: {spark.sparkContext.uiWebUrl}")

    input("\nPress ENTER to stop Spark...")

finally:
    spark.stop()