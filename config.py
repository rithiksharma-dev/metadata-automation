import os

PROJECT_ID = "ge-appliances-enterprise"
REGION = "us-central1"
REPOSITORY_ID = "dataform-poc"

GITHUB_OWNER = 'rithiksharma-dev'
GITHUB_REPO = 'dataform-poc'
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
GITHUB_REPO = f"https://{GITHUB_TOKEN}@github.com/{GITHUB_OWNER}/{GITHUB_REPO}.git"
DATAFORM_REPO = "dataform-poc"
LOCAL_REPO = "/workspace/dataform-poc"
BRANCH = "main"
METADATA_DATESET = "edf_metadata"
METADATA_TABLE = "stg_table_config"

CONFIG_FILE = (
    f"{LOCAL_REPO}/definitions/config/tables_metadata.js"
 )

SERVICE_ACCOUNT = "1039334340512-compute@developer.gserviceaccount.com"