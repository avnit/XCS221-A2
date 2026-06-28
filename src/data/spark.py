from pyspark.sql import SparkSession
from logger import Log4J
import sys
import utils
import folium

# Create a SparkSession
spark = utils.get_spark_session("StanfordLandmarks")
logger = Log4J(spark)

filename = sys.argv[0]

path = "stanford-landmarks.json"

logger.info(f"Reading data from {path}")
# Read the JSON file into a DataFrame
df = utils.read_json(spark, path)

# Show the DataFrame
df.show()
logger.info("DataFrame displayed successfully")


df2 = utils.read_csv(spark, "data.csv")

#df2.write.mode("overwrite").saveAsTable("landmarks")

# Show the second DataFrame
df2.show()
logger.info("Second DataFrame displayed successfully")

# Prepare right DataFrame for join
df_right = df.selectExpr("landmark as l1", "geo as geo2", "amenity as am2")

# Join using explicit condition
df2_selected = df2.select("landmark", "amenity", "geo", "type", "year_built", "capacity") \
    .join(df_right, df2["landmark"] == df_right["l1"], how="inner")

df2_selected.show()

# transformation
df_filtered_group = df2_selected.groupby(df2_selected["amenity"])
count_df_filtered_group = df_filtered_group.count()
count_df_filtered_group.show()
logger.info("Grouped DataFrame displayed successfully")
input("Press Enter to continue...")

# Extract geo column, split into lat/lon, and collect to driver
# geo_list = (
#     df2_selected.select("geo")
#     .rdd
#     .map(lambda row: row["geo"])
#     .map(lambda geo: [float(x) for x in geo.replace("[", "").replace("]", "").split() if x.replace('.', '', 1).replace('-', '', 1).isdigit()])
#     .collect()
# )

# ts = len(geo_list)
# logger.info(f"Number of geo points: {ts}")



# # If your geo is comma-separated, use .split(",") instead of .split()
# # .map(lambda geo: [float(x) for x in geo.replace("[", "").replace("]", "").split(",")])

# # Center the map at the first point or a default location
# if geo_list:
#     m = folium.Map(location=geo_list[0], zoom_start=15)
#     for lat, lon in geo_list:
#         folium.Marker([lat, lon]).add_to(m)
#     m.save("stanford_landmarks_map.html")
#     logger.info("Map saved to stanford_landmarks_map.html")
# else:
#     logger.info("No geo data to plot.")

# input("Press Enter to continue...")

# df2.createOrReplaceTempView("landmarks")

# spark.sql("SELECT * FROM landmarks where amenity = 'food'").show()

# Stop the SparkSession
# spark.stop()