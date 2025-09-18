from flask import Flask, jsonify
from supabase import create_client, Client
import uuid
from datetime import datetime


SUPABASE_URL = "https://pmiuzxzsmgyjccbyotec.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InBtaXV6eHpzbWd5amNjYnlvdGVjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTgxNTgyNDIsImV4cCI6MjA3MzczNDI0Mn0.D5CbJvYPPzwUDqYOpWJtGwnzXYO1bAMvqmrBPbowEXY"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
app = Flask(__name__)

@app.route("/ping")
def ping():
    return jsonify({"message": "Backend is working!"})

@app.route("/test-supabase")
def test_supabase():
    try:
        response = supabase.table("testTable").select("*").execute()
        return jsonify({"data": response.data})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/insert-test")
def insert_test():
    try:
        new_row = {
            "task": "My first test task",
            "user_id": str(uuid.uuid4()),
            "inserted_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }
        response = supabase.table("testTable").insert(new_row).execute()
        return jsonify({"data": response.data})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5000, debug=True)
