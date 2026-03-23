# youtube lecture link :
# https://www.youtube.com/watch?v=aDCfzM7Cs7c&list=PLTsNSGeIpGnFiErPovNizG_2IP2RvrgnK&index=8
# databricks notebook link : https://dbc-c23efe59-4081.cloud.databricks.com/editor/notebooks/1568418139841963?o=7474650635295230

# 1. Read CSV File without header
flight_df = spark.read.format('csv')\
.option('header', 'false')\
.option('inferschema', 'false')\
.option('mode', 'FAILFAST')\
.load('/Volumes/spark_practical/spark_practical/spark_practical/2010-summary.csv') 
flight_df.show(10)

# 2. Column Header : Read CSV file with column header
flight_df_header = spark.read.format('csv')\
    .option('header' , 'true')\
    .option('mode', 'FAILFAST')\
    .option('inferschema', 'false')\
    .load('/Volumes/spark_practical/spark_practical/spark_practical/2010-summary.csv')
flight_df_header.show(10)
# flight_df_header  .option

# 3. print schema of a dataframe
flight_df.printSchema()
flight_df_header.printSchema()

# 4. Infer Schema: If you look at the count column above, it has been inferred as a string. 
# When inferSchema is set to true in Spark, it scans the data and attempts to automatically determine the schema.
flight_df_infer_schema = spark.read.format('csv')\
                        .option('header', 'true')\
                        .option('inferschema', 'true')\
                        .option('mode', 'FAILFAST')\
                        .load('/Volumes/spark_practical/spark_practical/spark_practical/2010-summary.csv')

flight_df_infer_schema.printSchema()

