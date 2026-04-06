@app.get("/logs")
def search_logs(user_id: str = None, action_type: str = None, status: str = None):
    cur = conn.cursor()

    query = "SELECT * FROM audit_logs WHERE 1=1"
    params = []

    if user_id:
        query += " AND user_id = %s"
        params.append(user_id)

    if action_type:
        query += " AND action_type = %s"
        params.append(action_type)

    if status:
        query += " AND status = %s"
        params.append(status)

    query += " ORDER BY timestamp DESC LIMIT 100"

    cur.execute(query, tuple(params))
    rows = cur.fetchall()
    cur.close()

    return rows