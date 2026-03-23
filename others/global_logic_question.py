# databricks notebook link : https://dbc-c23efe59-4081.cloud.databricks.com/editor/notebooks/3432425579365599?o=7474650635295230
# Global Logic Round 2 Question of spark interview :
# {“dept_id”:101,”e_id”:[10101,10102,10103]}

# {“dept_id”:102,”e_id”:[10201,10202]}
# So output would look like

# +———+——-+

# |  dept_id|  e_id |

# +———+——-+

# |  101    |  10101|

# |  101    |  10102|

# |  101    |  10103|

# |  102    |  10201|

# |  102    |  10202|


from pyspark.sql.functions import explode

# 1. Read the data in the form of list of dictionaries
data = [{"dept_id":101,"e_id":[10101,10102,10103]},{"dept_id":102,"e_id":[10201,10202]} ]

data_frame = spark.createDataFrame(data)

data_frame.printSchema()

# output of schema : If you see here both the columns are inferred as long and array of long respectively. 
# and we need to explaode this aaray column in order to flatten the data.
# root
#  |-- dept_id: long (nullable = true)
#  |-- e_id: array (nullable = true)
#  |    |-- element: long (containsNull = true)

# 2. Exploding aaray field : We can use explode function to flatten the data.
unnested_df = data_frame.select("dept_id",explode("e_id").alias("e_id_new"))
unnested_df.show()









