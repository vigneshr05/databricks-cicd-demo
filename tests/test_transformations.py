from pyspark.testing import assertDataFrameEqual
from demo_lib.transformations import clean_orders

SCHEMA = "order_id STRING, region STRING, amount INT"


def test_clean_orders(spark):
    input_df = spark.createDataFrame(
        [("O1", " north", 100),     # messy region → NORTH
         ("O2", "south", 0),        # amount 0 → filtered out
         ("O3", "East ", -5),       # negative → filtered out
         ("O4", None, 300)],        # no region → filtered out (NEW)
        SCHEMA)
    expected = spark.createDataFrame([("O1", "NORTH", 100)], SCHEMA)

    assertDataFrameEqual(clean_orders(input_df), expected)