# Notes Service — Setup & Run Commands

## Prerequisites

- Python 3.13+
- MongoDB running locally on port 27017

---

## 1. Install MongoDB (if not already installed)

```bash
# macOS (Homebrew)
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community

# Verify it's running
mongosh --eval "db.runCommand({ connectionStatus: 1 })"
```

---

## 2. Set up Python environment

```bash
# From the project root
cd /Users/umair/projects/intern_test

# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r notes_service_fixed/requirements.txt
```

---

## 4. Run the app

```bash
cd notes_service_fixed
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: http://localhost:8000

Interactive docs (Swagger UI): http://localhost:8000/docs

---

## 5. Verify it works

```bash
# Create a note
curl -s -X POST http://localhost:8000/notes/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Hello", "content": "World", "tags": ["test"]}' | python3 -m json.tool

# List notes (page 1)
curl -s "http://localhost:8000/notes/?page=1&size=10" | python3 -m json.tool

# Search notes
curl -s "http://localhost:8000/notes/search?q=hello" | python3 -m json.tool
```