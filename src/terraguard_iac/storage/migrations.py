SCHEMA_VERSION = 1

def current_schema_version(connection):
    connection.execute("CREATE TABLE IF NOT EXISTS metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
    row = connection.execute("SELECT value FROM metadata WHERE key='schema_version'").fetchone()
    return int(row[0]) if row else 0
