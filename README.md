# blackboard-ghw-challenge

# 🤖 Backboard Assistant Project

A Python-based project demonstrating how to use the Backboard API to create assistants, upload documents, and interact with them using threads and streaming responses.

---

## 🚀 Features

* ✅ Create an assistant using Backboard API
* ✅ Upload documents to the assistant
* ✅ Wait for document indexing
* ✅ Create conversation threads
* ✅ Send messages and receive streamed responses

---

## 🛠 Tech Stack

* Python 3.12
* backboard-sdk
* asyncio
* python-dotenv

---

## ⚙️ Setup

```bash
git clone https://github.com/InsightNav/blackboard-ghw-challenge/tree/rag_implementation
cd blackboard-ghw-challenge
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```
API_KEY=your_actual_api_key_here
```

Copy and paste the assistant_id after generating it with the help of test.py

```
ASSISTANT_ID=YOUR-GENERATED-ASSISANT-ID
```
---

## ▶️ How to Run

Run the scripts in sequence:

```bash
python3 test.py
python3 challenge3.py
```

---

## 📄 Document Upload Flow

The project includes functionality to:

1. Upload a PDF document to the assistant
2. Wait until the document is indexed
3. Query the assistant based on the uploaded content

Example prompt used:

```
What are the key points in the uploaded document?
```

---

## ⚠️ Common Issues

* **API Key Error**
  Ensure `.env` is loaded and `API_KEY` is valid.

* **NoneType Header Error**
  Happens when `API_KEY` is not set properly.

* **NameError (assistant not defined)**
  Make sure correct variables are used when creating threads.

---

## 📌 Notes

* Make sure your document file (e.g., `data.pdf`) exists in the project directory
* Use `dotenv.load_dotenv()` if environment variables are not loading

---

## 📜 License

This project is for learning and experimentation purposes.
