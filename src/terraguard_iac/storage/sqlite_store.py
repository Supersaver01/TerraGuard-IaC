import sqlite3
from pathlib import Path

class SQLiteFindingStore:
    def __init__(self, path=":memory:"):
        self.path = str(path)
        self.connection = sqlite3.connect(self.path)
        self.connection.execute("CREATE TABLE IF NOT EXISTS findings (rule_id TEXT, asset_id TEXT, severity TEXT, payload TEXT, PRIMARY KEY(rule_id, asset_id))")
    def save(self, finding):
        import json
        self.connection.execute("INSERT OR REPLACE INTO findings VALUES (?, ?, ?, ?)", (finding.rule_id, finding.asset_id, finding.severity, json.dumps(finding.to_dict())))
        self.connection.commit()
    def count(self): return self.connection.execute("SELECT COUNT(*) FROM findings").fetchone()[0]
    def close(self): self.connection.close()
