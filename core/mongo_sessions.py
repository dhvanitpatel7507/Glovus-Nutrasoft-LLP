"""
MongoDB-backed Django session engine.

Stores session documents directly in MongoDB's `sessions` collection with TTL
expiry so the application operates without SQLite or any relational database.
"""
from datetime import datetime, timezone

from django.contrib.sessions.backends.base import CreateError, SessionBase
from django.utils import timezone as dj_timezone

from core.db import sessions_col


class SessionStore(SessionBase):
    """Persist Django sessions inside MongoDB."""

    def load(self):
        doc = sessions_col().find_one(
            {
                "_id": self.session_key,
                "expire_date": {"$gt": datetime.now(timezone.utc)},
            }
        )
        if doc:
            return self.decode(doc["session_data"])
        self._session_key = None
        return {}

    def exists(self, session_key):
        if not session_key:
            return False
        return (
            sessions_col().count_documents({"_id": session_key}, limit=1) > 0
        )

    def create(self):
        while True:
            self._session_key = self._get_new_session_key()
            try:
                self.save(must_create=True)
            except CreateError:
                continue
            self.modified = True
            return

    def save(self, must_create=False):
        if self.session_key is None:
            return self.create()
        data = self.encode(self._get_session(no_load=must_create))
        expire_dt = self.get_expiry_date()
        if dj_timezone.is_naive(expire_dt):
            expire_dt = dj_timezone.make_aware(expire_dt, timezone.utc)

        if must_create:
            if self.exists(self.session_key):
                raise CreateError
            sessions_col().insert_one(
                {
                    "_id": self.session_key,
                    "session_data": data,
                    "expire_date": expire_dt,
                }
            )
        else:
            sessions_col().update_one(
                {"_id": self.session_key},
                {"$set": {"session_data": data, "expire_date": expire_dt}},
                upsert=True,
            )

    def delete(self, session_key=None):
        key = session_key or self.session_key
        if key:
            sessions_col().delete_one({"_id": key})

    @classmethod
    def clear_expired(cls):
        sessions_col().delete_many({"expire_date": {"$lte": datetime.now(timezone.utc)}})
