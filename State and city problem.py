from pyspark import SparkConf
from pyspark import SparkContext
from pyspark.sql import SparkSession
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

list1 = ["State->TN~city->Chennai","State->Kerela~city->Trivandrum"]

rddf = sc.parallelize(list1)


res1 = rddf.flatMap(lambda x:x.split("~"))

print(res1.collect())


res2 = res1.filter(lambda x: 'State' in x)

print(res2.collect())


res3= res1.filter(lambda x: 'city' in x)

print(res3.collect())

states = res2.map(lambda x: x.replace("State->"," "))

print(states.collect())

city = res3.map(lambda x:x.replace("city->"," "))

print(city.collect())
















