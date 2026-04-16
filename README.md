# blackboard-ghw-challenge

# 🤖 Blackboard Assistant Challenge

A Python-based project demonstrating how to use the Blackboard API to create assistants, manage threads, and interact with intelligent conversation systems. This project includes multi-step challenges to help you master the Blackboard SDK.

---

## 🚀 Project Overview

- **assistant_id.py** - Generate and store an assistant ID
- **create_a_thread.py** - Create conversation threads with the assistant
- **challenge4/** - Multi-step challenge exercises (step1-7)(includes steps to give your assistant brain and retain memories)

---

## 🛠 Tech Stack

* Python 3.12+
* backboard-sdk
* python-dotenv
* asyncio

---

## ⚙️ Setup

### Clone the repository

```bash
git clone https://github.com/InsightNav/blackboard-ghw-challenge/tree/Giving-Assistant-A-Brain
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Configuration

Create a `.env` file in the root directory with your API credentials:

```env
API_KEY=your_actual_api_key_here
```

---

## ▶️ How to Run

### Step 1: Generate Assistant ID

```bash
python3 assistant_id.py
```

Copy the generated assistant ID and add it to your `.env` file.

### Step 2: Create a Thread

```bash
python3 create_a_thread.py
```

### Step 3: Challenge Exercises

Run the challenge steps in sequence:

```bash
python3 challenge4/step1.py
python3 challenge4/step2.py
# ... continue through step7.py
```

---

## 📌 Project Structure

```
.
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
├── .env                     # Environment variables (create this)
├── assistant_id.py          # Assistant initialization
├── create_a_thread.py       # Thread creation
└── challenge4/              # Challenge exercises
    ├── step1.py
    ├── step2.py
    ├── step3.py
    ├── step4.py
    ├── step5.py
    ├── step6.py
    └── step7.py
```

---

## ⚠️ Common Issues

* **API Key Error** - Ensure `.env` is in the root directory and `API_KEY` is valid
* **NoneType Header Error** - Check that `API_KEY` is properly loaded from environment variables
* **NameError: name 'assistant_id' is not defined** - Ensure you've run `assistant_id.py` first and set the `ASSISTANT_ID` in `.env`
* **Import Error with backboard** - Run `pip install --upgrade backboard-sdk`

---

## 📝 Notes

* Always use `dotenv.load_dotenv()` to load environment variables
* The `.env` file should never be committed to version control (see `.gitignore`)
* Use async/await patterns when calling API methods for better performance

---

## 📜 License

MIT

---
KEEP LEARNING , KEEP BUILDING
