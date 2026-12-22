from .connection import get_connection

def create_table():
    con = get_connection()
    cur = con.cursor()

    # We'll execute schema.sql here.
    with open("src/fun_facts/database/schema.sql", "r") as file:
        schema = file.read()

    cur.executescript(schema)

    con.commit()
    con.close()

def add_community(name):
    con = get_connection()
    cur = con.cursor()

    cur.execute(
        "INSERT INTO communities (name) VALUES (?)",
        (name,)
    )

    con.commit()
    con.close()

def add_category(name):
    con = get_connection()
    cur = con.cursor()
    
    cur.execute(
            "INSERT INTO categories (name) VALUES (?)",
            (name,)
        )
    
    con.commit()
    con.close()

def add_fact(fact, scope, image=None, source=None):
    con = get_connection()
    cur = con.cursor()
        
    cur.execute(
                """INSERT INTO facts (fact, scope, image, source)
VALUES (?, ?, ?, ?) """,
(fact, scope, image, source)
            )
    fact_id = cur.lastrowid
    con.commit()
    con.close()
    return fact_id

def assign_community(fact_id, community_name):
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
    SELECT id FROM communities WHERE name = ?
    """, (community_name,))
    result = cur.fetchone()
    if result is None:
        con.close()
        raise ValueError(f"Community '{community_name}' not found")
    community_id = result[0]

    cur.execute("""
    INSERT INTO fact_communities (fact_id, community_id)
VALUES (?, ?);""",
(fact_id, community_id))
    con.commit()
    con.close()

def assign_category(fact_id, category_name):
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        SELECT id FROM categories WHERE name = ?
        """, (category_name,))
    result = cur.fetchone()
    if result is None:
        con.close()
        raise ValueError(f"Community '{category_name}' not found")
    category_id = result[0]
    cur.execute("""
    INSERT INTO fact_categories (fact_id, category_id)
VALUES (?, ?);""",
(fact_id, category_id))
    con.commit()
    con.close()


def get_random_fact(community_name):
    con = get_connection()
    cur = con.cursor()
    if (community_name == "random"):
        cur.execute("""
        SELECT fact FROM facts
        ORDER BY RANDOM()
        LIMIT 1""")
    else:
        cur.execute("""
            SELECT facts.fact
            FROM facts
            JOIN fact_communities
                ON facts.id = fact_communities.fact_id
            JOIN communities
                ON fact_communities.community_id = communities.id
            WHERE communities.name = ?
            ORDER BY RANDOM()
            LIMIT 1
        """, (community_name,))

    result = cur.fetchone()

    con.close()

    if result is None:
        return None

    return result[0]

def get_all_communities():
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
    SELECT name FROM communities
    """)
    result=cur.fetchall()
    con.close()
    return [row[0] for row in result]

def get_all_categories():
    con = get_connection()
    cur = con.cursor()

    cur.execute("SELECT name FROM categories")
    result = cur.fetchall()

    con.close()

    return [row[0] for row in result]

def get_random_fact_by_category(category_name):
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        SELECT facts.fact
        FROM facts
        JOIN fact_categories
            ON facts.id = fact_categories.fact_id
        JOIN categories
            ON fact_categories.category_id = categories.id
        WHERE categories.name = ?
        ORDER BY RANDOM()
        LIMIT 1;
    """, (category_name,))
    result = cur.fetchone()

    con.close()

    if result is None:
        return None

    return result[0]

