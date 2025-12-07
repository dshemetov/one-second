# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "msgpack",
# ]
# ///
import json
import sqlite3

with open("message.json", "w", encoding="utf-8") as f:
    d = {}
    d["data"] = []
    for _ in range(200):
        d["data"].append(
            {
                "id": 123,
                "name": "example",
                "value": 45.67,
                "category": "test",
                "active": True,
                "tags": ["sample", "json", "data"],
                "description": "This is a sample record for testing purposes with additional data",
            }
        )
    f.write(json.dumps(d))

with open("message.msgpack", "wb") as f:
    import msgpack

    d = {}
    d["data"] = []
    for _ in range(200):
        d["data"].append(
            {
                "id": 123,
                "name": "example",
                "value": 45.67,
                "category": "test",
                "active": True,
                "tags": ["sample", "json", "data"],
                "description": "This is a sample record for testing purposes with additional data",
            }
        )
    f.write(msgpack.packb(d))

c = sqlite3.connect("./indexed_db.sqlite")
cur = c.cursor()
cur.execute("DROP TABLE IF EXISTS my_table")
cur.execute("CREATE TABLE my_table (key INTEGER PRIMARY KEY, value TEXT)")
for i in range(10_000_000):
    cur.execute("INSERT INTO my_table (key, value) VALUES (?, ?)", (i, "value_%d" % i))
c.commit()
c.close()
c = sqlite3.connect("./unindexed_db.sqlite")
cur = c.cursor()
cur.execute("DROP TABLE IF EXISTS my_table")
cur.execute("CREATE TABLE my_table (key INTEGER, value TEXT)")
for i in range(10_000_000):
    cur.execute("INSERT INTO my_table (key, value) VALUES (?, ?)", (i, "value_%d" % i))
c.commit()
c.close()
