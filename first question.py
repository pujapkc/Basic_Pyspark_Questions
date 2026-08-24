from pyspark.sql import SparkSession

from pyspark.sql.functions import *

spark=SparkSession.builder.appName("Word Count").getOrCreate()

# df=spark.read.text("file.txt")
#
# words = df.select(
#     explode(split(col("value"), " ")).alias("word")
# )
#
#
# result = words.groupBy("word").count()
#
# result.show()

# ----------------------------------------------------------------------------------------------------
from pyspark import SparkContext
from pyspark.sql import SparkSession

l = [1,2,3,4]

# spark = SparkSession.builder.getOrCreate()

sc= spark.sparkContext

rdd =sc.parallelize(l)

print(rdd.collect())


