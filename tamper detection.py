@app.get("/verify")
def verify_logs():
    cur = conn.cursor()
    cur.execute("SELECT id, prev_hash, hash, event_id, user_id, action_type, status FROM audit_logs ORDER BY id")
    logs = cur.fetchall()

    previous_hash = None

    for log in logs:
        _, prev_hash, stored_hash, event_id, user_id, action_type, status = log

        data = {
            "event_id": event_id,
            "user_id": user_id,
            "action_type": action_type,
            "status": status
        }

        recalculated_hash = hashlib.sha256(
            (json.dumps(data, sort_keys=True) + (previous_hash or "")).encode()
        ).hexdigest()

        if stored_hash != recalculated_hash:
            return {"status": "FAILED", "message": f"Tampering detected at log ID {log[0]}"}

        previous_hash = stored_hash

    return {"status": "SUCCESS", "message": "Logs are intact"}