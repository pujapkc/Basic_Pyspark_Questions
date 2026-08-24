from pyspark import SparkConf
from pyspark import SparkContext
from pyspark.sql import SparkSession
from pyspark.sql.functions import expr
import os

# FORCE PYSPARK TO USE REAL PYTHON
os.environ["PYSPARK_PYTHON"] = r"C:\Users\Puja\AppData\Local\Programs\Python\Python310\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"C:\Users\Puja\AppData\Local\Programs\Python\Python310\python.exe"

conf = SparkConf() \
    .setAppName("pyspark") \
    .setMaster("local[*]") \
    .set("spark.driver.host", "localhost")

sc = SparkContext(conf=conf)

spark = SparkSession.builder.getOrCreate()

print("DONE==== START YOUR WORK👇")

data = [
    ("00000000", "06-26-2011", 200, "Exercise", "GymnasticsPro", "cash"),
    ("00000001", "05-26-2011", 300, "Exercise", "Weightlifting", "credit"),
    ("00000002", "06-01-2011", 100, "Exercise", "GymnasticsPro", "cash"),
    ("00000003", "06-05-2011", 100, "Gymnastics", "Rings", "credit"),
    ("00000004", "12-17-2011", 300, "Team Sports", "Field", "paytm"),
    ("00000005", "02-14-2011", 200, "Gymnastics", None, "cash")
]

rdd = sc.parallelize(data)


res = rdd.filter(lambda x: 'Gymnastics' in x)

print(type(data))

res.foreach(print)