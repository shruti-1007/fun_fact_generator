CREATE TABLE facts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fact TEXT NOT NULL,
    scope TEXT NOT NULL,
    image TEXT,
    source TEXT
);

CREATE TABLE communities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

CREATE TABLE fact_communities (
    fact_id INTEGER,
    community_id INTEGER,
    PRIMARY KEY (fact_id, community_id),
    FOREIGN KEY (fact_id) REFERENCES facts(id),
    FOREIGN KEY (community_id) REFERENCES communities(id)
);
CREATE TABLE fact_categories (
    fact_id INTEGER,
    category_id INTEGER,
    PRIMARY KEY (fact_id, category_id),
    FOREIGN KEY (fact_id) REFERENCES facts(id),
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

