import sqlite3
import json
import hashlib
import os
from typing import List, Dict, Optional

class RequestCache:
    def __init__(self, db_path: str = "mvp/data/cache/l1_cache.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS cache (
                    key TEXT PRIMARY KEY,
                    response TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.commit()

    def _hash_key(self, model: str, messages: List[Dict], extra_data: Dict = None) -> str:
        # Canonicalize messages
        data = {
            "model": model,
            "messages": messages,
            "extra": extra_data or {}
        }
        # Sort keys for stable hashing
        serialized = json.dumps(data, sort_keys=True)
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    def get(self, model: str, messages: List[Dict], extra_data: Dict = None) -> Optional[str]:
        key = self._hash_key(model, messages, extra_data)
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT response FROM cache WHERE key = ?", (key,))
            row = cursor.fetchone()
            if row:
                return row[0]
        return None

    def set(self, model: str, messages: List[Dict], response: str, extra_data: Dict = None):
        key = self._hash_key(model, messages, extra_data)
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO cache (key, response) VALUES (?, ?)",
                (key, response)
            )
            conn.commit()
