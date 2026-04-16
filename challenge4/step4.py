import os , dotenv , requests

dotenv.load_dotenv()

assistant_id = "your_assistant_id"

response = requests.post(
    f"https://app.backboard.io/api/assistants/{assistant_id}/memories/search",
    headers={"X-API-Key": os.getenv("API_KEY")},
    json={
        "query": "programming language preferences",
        "limit": 5
    }
)

results = response.json()
print(f"Found {results['total_count']} matching memories")

for memory in results["memories"]:
    print(f"[{memory['score']:.2f}] {memory['content']}")