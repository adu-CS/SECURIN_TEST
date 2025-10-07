import psycopg2
from psycopg2 import sql
'''DB_CONFIG = {
    "dbname": "RECIPES_SECURIN",
    "user": "postgres",
    "host": "localhost"
}
'''

def create_table_with_columns(db_name, user, host, port):
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=db_name,
            user=user,
            host=host,
            port=port
        )
        cur = conn.cursor()


        create_table_query=sql.SQL(""" 
            CREATE TABLE IF NOT EXISTS users (
                cuisine VARCHAR,
                title VARCHAR,
                rating Float,
                prep_time int,
                cook_time INT,
                total_time INT,
                description TEXT,
                nutrients JSONB,
                serves VARCHAR     
            )
        """)

        cur.execute(create_table_query)
        conn.commit()
    except psycopg2.Error as e:
        print("Error")
    finally:
        if conn:
            cur.close()
            conn.close()

if __name__ == "__main__":
    db_name = "RECIPES_SECURIN"
    user = "postgres"
    host = "localhost"
    port = "5432"

    create_table_with_columns(db_name, user, host, port)