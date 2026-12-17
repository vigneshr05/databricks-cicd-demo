from pyspark.sql import DataFrame, functions as F


def clean_orders(df: DataFrame) -> DataFrame:
    """Keep orders with a positive amount and standardise the region."""
    return (df.filter(F.col("amount") > 0)
              .withColumn("region", F.upper(F.trim(F.col("region")))))