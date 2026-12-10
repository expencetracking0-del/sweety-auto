import os, snowflake.connector, pandas as pd
from google.cloud import bigquery

sql = open("queries/business_matrix.sql").read()

conn = snowflake.connector.connect(
    account=os.environ["SNOWFLAKE_ACCOUNT"],
    user=os.environ["SNOWFLAKE_USER"],
    password=os.environ["SNOWFLAKE_PASSWORD"],
    warehouse=os.environ["SNOWFLAKE_WAREHOUSE"],
    authenticator="snowflake"
)
df = pd.read_sql(sql, conn)
print(f"Rows from Snowflake: {len(df)}")

client = bigquery.Client()
table_id = "starry-antonym-503613-i0.sweeity_data.business_matrix"
job = client.load_table_from_dataframe(df, table_id)
job.result()
print("Loaded to BigQuery!")
