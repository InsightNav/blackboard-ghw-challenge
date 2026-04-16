import requests
import os
import dotenv

dotenv.load_dotenv()

thread_id = "your_thread_id"
headers = {"X-API-Key": os.
           getenv("API_KEY")}

# Message with memory enabled
response = requests.post(
    f"https://app.backboard.io/api/threads/{thread_id}/messages",
    headers=headers,
    data={
        "content": "I prefer Python over JavaScript for backend development",
        "stream": "false",
        "memory": "Auto"
    }
)
# Later, in a different thread with the same assistant:
# The assistant will remember this preference!