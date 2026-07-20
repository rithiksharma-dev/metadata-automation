import json
import hashlib
import os

from google.cloud import bigquery

from config  import (
    PROJECT_ID,
    METADATA_DATESET,
    METADATA_TABLE,
    CONFIG_FILE
)

def get_metadata():
    client = bigquery.Client(project=PROJECT_ID)

    query = f"""
    SELECT bronze_table_name,
           table_name,
           pk_columns,
           source_system,
           watermark_column,
           partition_column,
           load_type
           FROM '{PROJECT_ID}{METADATA_DATESET}{METADATA_TABLE}' 
           WHERE is_active=TRUE
           ORDER BY table_name
                      """

    rows = client.query(query).result()
    metadata = []

    for row in rows:
        metadata.append({
            "bronze_table_name": row.bronze_table_name,
            "table_name": row.table_name,
            "pk_columns": row.pk_columns,
            "source_system": row.source_system,
            "watermark_column": row.watermark_column,
            "partition_column": row.partition_column,
            "load_type": row.load_type
        })

    return metadata

def _build_js(metadata):

    return (
        "module.exports = " + json.dumps(metadata, indent=2) + ";\n"
    )

def _file_hash(content):

    return hashlib.md5(content.encode()).hexdigest()

def export_metadata():
    metadata = get_metadata()
    js_content = _build_js(metadata)

    os.makedirs(os.path.dirname(CONFIG_FILE), exist_ok=True)

    existing = ""

    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE,"r") as f:
            existing = f.read()

    if _file_hash(existing) == _file_hash(js_content):
        print("Metadata unchanged....")
        return False

    with open(CONFIG_FILE,"w") as f:
        f.write(js_content)
        print(f"Metadata written to {CONFIG_FILE}")
        return True