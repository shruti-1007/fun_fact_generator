
from .connection import get_connection


COMMUNITIES = ["Newar", "Tamang", "Tharu", "Rai"]

CATEGORIES = [
    "Festivals & Celebrations",
    "Traditions & Customs",
    "Food & Cuisine",
    "Languages & Literature",
    "Art, Architecture & Crafts",
    "Folklore & Stories",
    "Historical Heritage",
    "Music & Dance"
]


FACTS = [
    # ---------------- NEWAR ----------------
    {
        "fact": "Indra Jatra is an important festival celebrated in the Kathmandu Valley, particularly among Newar communities.",
        "scope": "community",
        "source": "https://www.cambridge.org/engage/coe/article-details/67d3fd86fa469535b930c26a",
        "communities": ["Newar"],
        "categories": ["Festivals & Celebrations"]
    },
    {
        "fact": "Yomari Punhi is associated with the preparation and sharing of yomari, a steamed rice-flour dumpling.",
        "scope": "community",
        "source": "https://www.unesco.org/en/articles/community-practice-national-inventory-nepals-efforts-safeguarding-intangible-cultural-heritage",
        "communities": ["Newar"],
        "categories": ["Festivals & Celebrations", "Food & Cuisine"]
    },
    {
        "fact": "Nepal Bhasa has a long written literary tradition and has historically been written using scripts including Ranjana and Bhujimol.",
        "scope": "community",
        "source": "https://giwmscdnone.gov.np/media/pdf_upload/Indigenous_Languages_Nepal%20%281%29_zinpct6.pdf",
        "communities": ["Newar"],
        "categories": ["Languages & Literature", "Historical Heritage"]
    },
    {
        "fact": "Guthi institutions have traditionally supported the organization of festivals, religious activities, and community welfare among Newars.",
        "scope": "community",
        "source": "https://www.tandfonline.com/doi/full/10.1080/09669582.2024.2316298",
        "communities": ["Newar"],
        "categories": ["Traditions & Customs", "Historical Heritage"]
    },

    # ---------------- TAMANG ----------------
    {
        "fact": "Sonam Lhosar is celebrated as the New Year by Tamang communities.",
        "scope": "community",
        "source": "https://nepalipatro.com.np/blog/en/sonam-lhosar/",
        "communities": ["Tamang"],
        "categories": ["Festivals & Celebrations"]
    },
    {
        "fact": "Tamang Selo is a traditional musical form commonly performed with the Damphu drum.",
        "scope": "community",
        "source": "https://giwmscdnone.gov.np/media/pdf_upload/%E0%A4%B8%E0%A5%8D%E0%A4%B5%E0%A4%BE%E0%A4%B8%E0%A5%8D%E0%A4%A5%E0%A5%8D%E0%A4%AF%2C%20%E0%A4%B6%E0%A4%BE%E0%A4%B0%E0%A5%80%E0%A4%B0%E0%A4%BF%E0%A4%95%20%E0%A4%A4%E0%A4%A5%E0%A4%BE%20%E0%A4%B8%E0%A4%BF%E0%A4%B0%E0%A5%8D%E0%A4%9C%E0%A4%A8%E0%A4%BE%E0%A4%A4%E0%A5%8D%E0%A4%AE%E0%A4%95%20%E0%A4%95%E0%A4%B2%E0%A4%BE%20%E0%A4%95%E0%A4%95%E0%A5%8D%E0%A4%B7%E0%A4%BE%208%20%28%E0%A4%85%E0%A4%99%E0%A5%8D%E0%A4%97%E0%A5%8D%E0%A4%B0%E0%A5%87%E0%A4%9C%E0%A5%80%20%E0%A4%85%E0%A4%A8%E0%A5%81%E0%A4%B5%E0%A4%BE%E0%A4%A6%29_mxy4m6m.pdf",
        "communities": ["Tamang"],
        "categories": ["Music & Dance"]
    },
    {
        "fact": "Tamang communities have distinct language varieties, and Tamang language has been promoted through educational and media initiatives.",
        "scope": "community",
        "source": "https://disclosuresservice.ifc.org/api/File/downloadfile?id=%5C35701_EarlyDisclosure%5CUT-1+Non-Technical+Updated+ESIA+-+Combined+Report.pdf",
        "communities": ["Tamang"],
        "categories": ["Languages & Literature"]
    },
    {
        "fact": "Traditional Tamang skills documented in Nepal include cloth making, basket and rope making, handmade paper production, and wooden crafts.",
        "scope": "community",
        "source": "https://disclosuresservice.ifc.org/api/File/downloadfile?id=%5C35701_EarlyDisclosure%5CUT-1+Non-Technical+Updated+ESIA+-+Combined+Report.pdf",
        "communities": ["Tamang"],
        "categories": ["Art, Architecture & Crafts"]
    },
    {
        "fact": "Oral traditions have played an important role in preserving Tamang community history and mythology.",
        "scope": "community",
        "source": "https://disclosuresservice.ifc.org/api/File/downloadfile?id=%5C35701_EarlyDisclosure%5CUT-1+Non-Technical+Updated+ESIA+-+Combined+Report.pdf",
        "communities": ["Tamang"],
        "categories": ["Folklore & Stories", "Historical Heritage"]
    },

    # ---------------- THARU ----------------
    {
        "fact": "Maghi is an important festival that marks the traditional New Year for many Tharu communities.",
        "scope": "community",
        "source": "https://ntb.gov.np/en/exploring-tharu-culture-in-chitwan-nepals-indigenous-heritage",
        "communities": ["Tharu"],
        "categories": ["Festivals & Celebrations"]
    },
    {
        "fact": "Dhikri is a traditional Tharu food prepared using steamed rice flour.",
        "scope": "community",
        "source": "https://moitfe.lumbini.gov.np/media/publications/Lumbini_Visitor_Guide_Book.pdf",
        "communities": ["Tharu"],
        "categories": ["Food & Cuisine"]
    },
    {
        "fact": "Tharu languages are used in everyday family and community communication, including cultural and social activities.",
        "scope": "community",
        "source": "https://elibrary.tucl.edu.np/JQ99OgQIizUxyjI9nB0on9OyLkqsGIf4/api/core/bitstreams/9b7a8a73-a6fd-4bd1-b97f-400cbc62d5af/content",
        "communities": ["Tharu"],
        "categories": ["Languages & Literature"]
    },
    {
        "fact": "Traditional Tharu homes in some regions feature mural artwork made using natural materials such as clay and ash.",
        "scope": "community",
        "source": "https://ntb.gov.np/en/exploring-tharu-culture-in-chitwan-nepals-indigenous-heritage",
        "communities": ["Tharu"],
        "categories": ["Art, Architecture & Crafts"]
    },
    {
        "fact": "Jhumra and Lathi Nach are among the traditional dances performed in Tharu communities.",
        "scope": "community",
        "source": "https://moitfe.lumbini.gov.np/media/publications/Lumbini_Visitor_Guide_Book.pdf",
        "communities": ["Tharu"],
        "categories": ["Music & Dance"]
    },
    {
        "fact": "Tharu women have traditional skills in weaving fiber and making crafts such as baskets, trays, and mats.",
        "scope": "community",
        "source": "https://moitfe.lumbini.gov.np/media/publications/Lumbini_Visitor_Guide_Book.pdf",
        "communities": ["Tharu"],
        "categories": ["Art, Architecture & Crafts", "Traditions & Customs"]
    },
    {
        "fact": "Ashtimki Chitra is a traditional wall-art practice associated with some Tharu communities.",
        "scope": "community",
        "source": "https://centipedia.org/articles/tharu-people",
        "communities": ["Tharu"],
        "categories": ["Folklore & Stories", "Art, Architecture & Crafts"]
    },

    # ---------------- RAI ----------------
    {
        "fact": "Sakela is an important cultural celebration among Kirat Rai communities.",
        "scope": "community",
        "source": "https://www.nepjol.info/index.php/litstud/article/download/39537/30244/115038",
        "communities": ["Rai"],
        "categories": ["Festivals & Celebrations"]
    },
    {
        "fact": "Sakela Sili is a traditional dance performed by Kirat Rai communities, with movements that can represent agricultural activities and relationships with nature.",
        "scope": "community",
        "source": "https://www.nepjol.info/index.php/litstud/article/download/39537/30244/115038",
        "communities": ["Rai"],
        "categories": ["Music & Dance", "Traditions & Customs"]
    },
    {
        "fact": "Mundhum, also written as Mundum, is an important oral religious and cultural tradition among Kirat Rai communities.",
        "scope": "community",
        "source": "https://documents1.worldbank.org/curated/en/099012824100044115/pdf/P17872219a423f0941a3ee1b46896c4d196.pdf",
        "communities": ["Rai"],
        "categories": ["Folklore & Stories", "Historical Heritage"]
    },
    {
        "fact": "Rai communities include multiple subgroups, such as Khaling and Kulung, with distinct languages and cultural practices.",
        "scope": "community",
        "source": "https://documents1.worldbank.org/curated/en/099012824100044115/pdf/P17872219a423f0941a3ee1b46896c4d196.pdf",
        "communities": ["Rai"],
        "categories": ["Languages & Literature", "Historical Heritage"]
    },
    {
        "fact": "Sakela performances commonly include group dancing, singing, and traditional musical instruments such as the dhol and jhyamta.",
        "scope": "community",
        "source": "https://elibrary.tucl.edu.np/JQ99OgQIizUxyjI9nB0on9OyLkqsGIf4/api/core/bitstreams/f5b01556-d4ab-4963-a500-11f326d13dee/content",
        "communities": ["Rai"],
        "categories": ["Music & Dance", "Art, Architecture & Crafts"]
    }
]


def seed_database():
    con = get_connection()
    cur = con.cursor()

    try:
        # Add communities
        for community in COMMUNITIES:
            cur.execute(
                "INSERT OR IGNORE INTO communities (name) VALUES (?)",
                (community,)
            )

        # Add categories
        for category in CATEGORIES:
            cur.execute(
                "INSERT OR IGNORE INTO categories (name) VALUES (?)",
                (category,)
            )

        # Add facts and relationships
        for item in FACTS:
            cur.execute(
                "SELECT id FROM facts WHERE fact = ?",
                (item["fact"],)
            )

            result = cur.fetchone()

            if result:
                fact_id = result[0]
            else:
                cur.execute(
                    """
                    INSERT INTO facts (fact, scope, source)
                    VALUES (?, ?, ?)
                    """,
                    (item["fact"], item["scope"], item["source"])
                )
                fact_id = cur.lastrowid

            for community in item["communities"]:
                cur.execute(
                    "SELECT id FROM communities WHERE name = ?",
                    (community,)
                )
                community_id = cur.fetchone()[0]

                cur.execute(
                    """
                    INSERT OR IGNORE INTO fact_communities
                    (fact_id, community_id)
                    VALUES (?, ?)
                    """,
                    (fact_id, community_id)
                )

            for category in item["categories"]:
                cur.execute(
                    "SELECT id FROM categories WHERE name = ?",
                    (category,)
                )
                category_id = cur.fetchone()[0]

                cur.execute(
                    """
                    INSERT OR IGNORE INTO fact_categories
                    (fact_id, category_id)
                    VALUES (?, ?)
                    """,
                    (fact_id, category_id)
                )

        con.commit()

    except Exception:
        con.rollback()
        raise

    finally:
        con.close()
