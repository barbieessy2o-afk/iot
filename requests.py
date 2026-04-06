from fastapi import FastAPI, Request
from pydantic import BaseModel
import hashlib
import uuid
import json
import psycopg2
from datetime import datetime

app = FastAPI()

# DB connection (update credentials)
conn = psycopg2.connect(
    dbname="audit_db",
    user="postgres",
    password="password",
    host="localhost",
    port="5432"
)

# -------- Models --------
class LogEvent(BaseModel):
    user_id: str
    user_role: str
    action_type: str   # QUERY or TRADE
    query_text: str = None
    trade_data: dict = None
    status: str

# -------- Hash Function --------
def generate_hash(data: dict, prev_hash: str):
    record_string = json.dumps(data, sort_keys=True) + (prev_hash or "")
    return hashlib.sha256(record_string.encode()).hexdigest()

# -------- Get Last Hash --------
def get_last_hash():
    cur = conn.cursor()
    cur.execute("SELECT hash FROM audit_logs ORDER BY id DESC LIMIT 1")
    result = cur.fetchone()
    cur.close()
    return result[0] if result else None

# -------- Insert Log --------
@app.post("/log")
async def create_log(event: LogEvent, request: Request):
    cur = conn.cursor()

    prev_hash = get_last_hash()

    log_data = {
        "event_id": str(uuid.uuid4()),
        "timestamp": str(datetime.utcnow()),
        "user_id": event.user_id,
        "action_type": event.action_type,
        "query_text": event.query_text,
        "trade_data": event.trade_data,
        "status": event.status
    }

    hash_value = generate_hash(log_data, prev_hash)

    cur.execute("""
        INSERT INTO audit_logs (
            event_id, user_id, user_role, ip_address,
            action_type, query_text, trade_data,
            status, prev_hash, hash
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        log_data["event_id"],
        event.user_id,
        event.user_role,
        request.client.host,
        event.action_type,
        event.query_text,
        json.dumps(event.trade_data) if event.trade_data else None,
        event.status,
        prev_hash,
        hash_value
    ))

    conn.commit()
    cur.close()

    return {"message": "Log recorded", "hash": hash_value}