import os
import pyspark.sql

def get_spark_session(app_name):
    spark = pyspark.sql.SparkSession.builder.appName(app_name).enableHiveSupport().getOrCreate()
    return spark

def read_json(spark, path):
    df = spark.read.json(path)
    return df

def read_csv(spark, path):
    df = spark.read.csv(path, header=True, inferSchema=True)
    return df

