import dlt
import requests
import os

FLASK_API_URL = os.getenv("FLASK_API_URL", "http://mock-server:5000/api/customers")

@dlt.resource(name="customers", write_disposition="merge", primary_key="customer_id")
def fetch_flask_customers():
    page = 1
    limit = 10
    while True:
        response = requests.get(f"{FLASK_API_URL}?page={page}&limit={limit}")
        if response.status_code != 200:
            break
        
        data = response.json()
        customers = data.get("data", [])
        if not customers:
            break
        
        yield customers
        
        if len(customers) < limit:
            break
        page += 1

def run_ingestion():
    pipeline = dlt.pipeline(
        pipeline_name="flask_to_postgres",
        destination="postgres",
        dataset_name="public"
    )
    
    load_info = pipeline.run(fetch_flask_customers())
    return load_info
