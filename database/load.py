import json
import psycopg2
from psycopg2.extras import execute_values

def load_data(db, user, host="localhost", port=5432, batch_size=1000, start_index=0, end_index=None):
    file_path = "./US_recipes_null.json"

    with open(file_path, 'r') as f:
        json_data = json.load(f)

    recipes = list(json_data.values())
    total = len(recipes)

    if end_index is None or end_index > total:
        end_index = total
    recipes = recipes[start_index:end_index]

    conn = psycopg2.connect(
        database=db,
        user=user,
        host=host,
        port=port
    )
    cursor = conn.cursor()

    insert_query = """
        INSERT INTO users (
            cuisine, title, rating, prep_time, cook_time, total_time, description, nutrients
        ) VALUES %s;
    """

    batch = []
    for i, item in enumerate(recipes, start=start_index + 1):
        cuisine = item.get("cuisine")
        title = item.get("title")
        rating = item.get("rating")
        prep_time = item.get("prep_time")
        cook_time = item.get("cook_time")
        total_time = item.get("total_time")
        description = item.get("description")
        nutrients = json.dumps(item.get("nutrients")) if item.get("nutrients") else None

        batch.append((cuisine, title, rating, prep_time, cook_time, total_time, description, nutrients))

        if len(batch) >= batch_size:
            execute_values(cursor, insert_query, batch)
            conn.commit()
            print(f"Inserted batch up to record {i}")
            batch.clear()

    if batch:
        execute_values(cursor, insert_query, batch)
        conn.commit()
        print(f"Inserted final batch of {len(batch)} records")

    cursor.close()
    conn.close()
    print("Data Loaded")

if __name__ == "__main__":
    load_data(
        db="RECIPES_SECURIN",
        user="postgres",
        host="localhost",
        batch_size=1000,
        start_index=0,
        end_index=None  
    )
