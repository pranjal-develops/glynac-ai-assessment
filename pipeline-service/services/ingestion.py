import dlt
import requests
from database import DATABASE_URL

def fetch_flask_data():
    url = "http://mock-server:5000/api/customers"
    page = 1
    limit = 10
    
    while True:
        print(f"Fetching page {page}...")
        response = requests.get(url, params={"page": page, "limit": limit})
        response.raise_for_status()
        
        json_data = response.json()
        customers = json_data.get("data", [])
        
        if not customers:
            break
            
        yield customers
        page += 1

def run_ingestion():
    pipeline = dlt.pipeline(
        pipeline_name="flask_to_postgres",
        destination="postgres",
        dataset_name="customer_data"
    )

    info = pipeline.run(
        fetch_flask_data(),
        table_name="customers",
        primary_key="customer_id",
        write_disposition="merge" 
    )

    return info
