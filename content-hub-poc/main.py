import os
import requests
import json
import psycopg2

label_studio_url = 'http://localhost:8080'
api_key = 'e3b3fe663f137cf21b1de9bed7f0816c27ee01a3'
project_id = 5
headers = {
    'Authorization': f'Token {api_key}',
    'Content-Type': 'application/json'
}

db_config = {
    'dbname': 'postgres',
    'user': 'postgres',
    'password': 'root',
    'host': 'localhost',
    'port': '5432'
}

# Set environment variables for Label Studio
os.environ['LABEL_STUDIO_DATABASE_ENGINE'] = 'postgresql'
os.environ['LABEL_STUDIO_DATABASE_NAME'] = db_config['dbname']
os.environ['LABEL_STUDIO_DATABASE_USER'] = db_config['user']
os.environ['LABEL_STUDIO_DATABASE_PASSWORD'] = db_config['password']
os.environ['LABEL_STUDIO_DATABASE_HOST'] = db_config['host']
os.environ['LABEL_STUDIO_DATABASE_PORT'] = db_config['port']

# os.system('label-studio init')
# os.system('label-studio start &')

def create_task_with_classification_tags(image_url, classification_tags):
    url = f'{label_studio_url}/api/projects/{project_id}/tasks'
    data = {
        "data": {
            "image": image_url
        },
        "annotations": [
            {
                "result": [
                    {
                        "from_name": "label",
                        "to_name": "image",
                        "type": "rectanglelabels",
                        "value": {
                            "x": 10,
                            "y": 20,
                            "width": 30,
                            "height": 40,
                            "rotation": 0
                        }
                    }
                ]
            }
        ],
        "classificationTags": classification_tags
    }

    response = requests.post(url, headers=headers, data=json.dumps(data))
    if response.status_code == 201:
        print("Task created successfully with classification tags.")
        print(response.json())
    else:
        print("Failed to create task with classification tags.")
        print(response.status_code, response.text)

def verify_task_in_db():
    try:
        conn = psycopg2.connect(**db_config)
        cur = conn.cursor()
        # cur.execute("SELECT * FROM task ORDER BY id DESC LIMIT 1;")
        cur.execute("SELECT * FROM public.annotations")
        row = cur.fetchone()
        if row:
            print("Latest task in database:", row)
        else:
            print("No tasks found in the database.")
        cur.close()
        conn.close()
    except Exception as e:
        print(f"An error occurred while connecting to the database: {e}")

if __name__ == "__main__":
    image_url = "https://content-hub-services.dev.hitachi-ai.io/swagger-ui/index.html"
    classification_tags = {
        "schemaId": "56c222e3-9b67-47c2-8081-5b49ef425f3c",
        "classificationJson": {
            "jobId": "azure_blob_storage_20240612_052420",
            "payloadId": "HK CWK series Operation Manual 30052024.pdf",
            "userId": "8103daf3-eb93-4746-a18f-e6d4ca9bd8cd",
            "classificationTags": {
                "DocumentAccessCategory": [],
                "DocumentCategory": [],
                "DocumentLanguage": [],
                "AdditionalMetadata": []
            }
        }
    }

    create_task_with_classification_tags(image_url, classification_tags)
    verify_task_in_db()
