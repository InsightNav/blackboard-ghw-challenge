import os , dotenv , requests

dotenv.load_dotenv()
 
memory_id = "your_memory_id"
assistant_id = "your_assistant_id"

response = requests.put(

f"https://app.backboard.io/api/assistants/{assistant_id}/memories/{memory_id}",
    headers={"X-API-Key": os.getenv("API_KEY")},
    json={
        "content": "User is a staff software engineer with 12 years of experience"
    }
)