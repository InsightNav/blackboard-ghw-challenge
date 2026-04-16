import os , dotenv , requests

dotenv.load_dotenv()

assistant_id = "your_assistant_id"

response = requests.get(
    f"https://app.backboard.io/api/assistants/{assistant_id}/memories",
    headers={"X-API-Key": os.getenv("API_KEY")}
)

stats = response.json()
print(f"Total memories: {stats['total_count']}")