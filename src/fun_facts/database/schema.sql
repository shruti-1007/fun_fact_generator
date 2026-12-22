CREATE TABLE IF NOT EXISTS facts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fact TEXT NOT NULL,
    scope TEXT NOT NULL,
    image TEXT,
    source TEXT
);
CREATE TABLE IF NOT EXISTS communities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS fact_communities (
    fact_id INTEGER,
    community_id INTEGER,
    PRIMARY KEY (fact_id, community_id),
    FOREIGN KEY (fact_id) REFERENCES facts(id),
    FOREIGN KEY (community_id) REFERENCES communities(id)
);
CREATE TABLE IF NOT EXISTS fact_categories (
    fact_id INTEGER,
    category_id INTEGER,
    PRIMARY KEY (fact_id, category_id),
    FOREIGN KEY (fact_id) REFERENCES facts(id),
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

