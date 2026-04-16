import os , dotenv , requests

dotenv.load_dotenv()

assistant_id = "your_assistant_id"

response = requests.get(
    f"https://app.backboard.io/api/assistants/{assistant_id}/memories",
    headers={"X-API-Key": os.getenv("API_KEY")}
)

memories = response.json()
for memory in memories["memories"]:
    print(f"Memory: {memory['content']}")