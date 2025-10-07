from fastapi import FastAPI, Query, HTTPException
import psycopg2
import re

app = FastAPI()

DB_CONFIG = {
    "database": "RECIPES_SECURIN",
    "user": "postgres",
    "host": "localhost"
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

@app.get("/")
def welcome():
    return {"Welcome"}

@app.get("/api/recipes")
def get_recipes(limit: int = Query(10, ge=1), page: int = Query(0, ge=0)):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT id, title, cuisine, rating, prep_time, cook_time, total_time, description, nutrients
        FROM users
        ORDER BY id
        LIMIT %s OFFSET %s
        """,
        (limit, page * limit),
    )
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return [
        {
            "id": r[0],
            "title": r[1],
            "cuisine": r[2],
            "rating": r[3],
            "prep_time": r[4],
            "cook_time": r[5],
            "total_time": r[6],
            "description": r[7],
            "nutrients": r[8],
        }
        for r in rows
    ]




@app.get("/api/recipes/search")
def search_recipes(
    title: str | None = None,
    cuisine: str | None = None,
    calories: str | None = None,       
    total_time: str | None = None,     
    rating: str | None = None,         
    limit: int = Query(50, ge=1, le=200),
):
    where_clauses = []
    params: list = []

    if title:
        where_clauses.append("title ILIKE %s")
        params.append(f"%{title}%")

    if cuisine:
        where_clauses.append("cuisine ILIKE %s")
        params.append(f"%{cuisine}%")


    if calories:
        m = re.match(r"^(<=|>=|=|<|>)?\s*(\d+)$", calories.strip())
        if not m:
            raise HTTPException(
                status_code=400,
                detail="Invalid calories filter. Use '<=400', '>=200', '=300'."
            )
        op = m.group(1) or "="
        val = int(m.group(2))
        where_clauses.append(f"( regexp_replace(nutrients->>'calories', '[^0-9]', '', 'g')::int {op} %s )")
        params.append(val)

    if total_time:
        m = re.match(r"^(<=|>=|=|<|>)?\s*(\d+)$", total_time.strip())
        if not m:
            raise HTTPException(status_code=400, detail="Invalid total_time filter. Use '<=30', '>=60'.")
        op = m.group(1) or "="
        val = int(m.group(2))
        where_clauses.append(f"( total_time {op} %s )")
        params.append(val)

    if rating:
        m = re.match(r"^(<=|>=|=|<|>)?\s*(\d+(\.\d+)?)$", rating.strip())
        if not m:
            raise HTTPException(status_code=400, detail="Invalid rating filter. Use '>=4.5', '<=3'.")
        op = m.group(1) or "="
        val = float(m.group(2))
        where_clauses.append(f"( rating {op} %s )")
        params.append(val)

    where_sql = ("WHERE " + " AND ".join(where_clauses)) if where_clauses else ""

    sql = f"""
        SELECT id, title, cuisine, rating, prep_time, cook_time, total_time, description, nutrients
        FROM users
        {where_sql}
        ORDER BY id
        LIMIT %s
    """
    params.append(limit)

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql, tuple(params))
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return [
        {
            "id": r[0],
            "title": r[1],
            "cuisine": r[2],
            "rating": r[3],
            "prep_time": r[4],
            "cook_time": r[5],
            "total_time": r[6],
            "description": r[7],
            "nutrients": r[8]
        }
        for r in rows
    ]
