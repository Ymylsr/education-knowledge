"""MongoDB 懒加载仓储：课程、题目、任务和历史。"""
from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any

from pymongo import ASCENDING, DESCENDING, MongoClient

from common.config.settings import settings


class MongoRepository:
    def __init__(self):
        self._client = None
        self._db = None

    @property
    def db(self):
        if self._db is None:
            self._client = MongoClient(settings.mongo_url, serverSelectionTimeoutMS=5000)
            self._db = self._client[settings.mongo_db_name]
            self._db.chat_message.create_index([("session_id", ASCENDING), ("ts", DESCENDING)])
            self._db.courses.create_index([("source_id", ASCENDING), ("course_name", ASCENDING)], unique=True)
            self._db.questions.create_index("question_code", unique=True)
            self._db.import_tasks.create_index("task_id", unique=True)
            self._db.import_tasks.create_index([("source_id", ASCENDING), ("content_hash", ASCENDING)])
        return self._db

    @staticmethod
    def _now() -> float:
        return datetime.now(timezone.utc).timestamp()

    def replace_courses(self, source_id: str, courses: list[dict]) -> None:
        self.db.courses.delete_many({"source_id": source_id})
        if courses:
            for course in courses:
                course["source_id"] = source_id
            self.db.courses.insert_many(courses)

    def replace_questions(self, source_id: str, questions: list[dict]) -> None:
        self.db.questions.delete_many({"source_id": source_id})
        if questions:
            for question in questions:
                question["source_id"] = source_id
            self.db.questions.insert_many(questions)

    def search_courses(self, keyword: str = "", course_code: str = "", limit: int = 20) -> list[dict]:
        query: dict[str, Any] = {}
        if course_code:
            query["course_code"] = course_code
        elif keyword:
            pattern = re.escape(keyword)
            query["$or"] = [
                {"course_name": {"$regex": pattern, "$options": "i"}},
                {"series_name": {"$regex": pattern, "$options": "i"}},
                {"description": {"$regex": pattern, "$options": "i"}},
                {"category": {"$regex": pattern, "$options": "i"}},
            ]
        return list(self.db.courses.find(query, {"_id": 0}).limit(limit))

    def search_questions(self, keyword: str = "", bank_name: str = "", bank_code: str = "", question_type: str = "", question_code: str = "", limit: int = 10) -> list[dict]:
        query: dict[str, Any] = {}
        if question_code:
            query["question_code"] = question_code
        if bank_code:
            query["bank_code"] = bank_code
        elif bank_name:
            query["bank_name"] = {"$regex": re.escape(bank_name), "$options": "i"}
        if question_type:
            query["question_type"] = question_type
        if keyword:
            query["stem"] = {"$regex": re.escape(keyword), "$options": "i"}
        return list(self.db.questions.find(query, {"_id": 0}).limit(limit))

    def list_banks(self, keyword: str = "", limit: int = 50) -> list[dict]:
        match = {"bank_name": {"$regex": re.escape(keyword), "$options": "i"}} if keyword else {}
        pipeline = [
            {"$match": match},
            {"$group": {"_id": {"bank_name": "$bank_name", "bank_code": "$bank_code"}, "count": {"$sum": 1}}},
            {"$sort": {"_id.bank_name": 1}},
            {"$limit": limit},
        ]
        return [{"bank_name": row["_id"]["bank_name"], "bank_code": row["_id"]["bank_code"], "count": row["count"]} for row in self.db.questions.aggregate(pipeline)]

    def update_task(self, task_id: str, status: str, **fields) -> None:
        document = {"task_id": task_id, "status": status, "updated_at": self._now(), **fields}
        self.db.import_tasks.update_one({"task_id": task_id}, {"$set": document, "$setOnInsert": {"created_at": self._now()}}, upsert=True)

    def append_task_event(self, task_id: str, node: str, status: str, detail: str = "") -> None:
        event = {"node": node, "status": status, "detail": detail, "ts": self._now()}
        self.db.import_tasks.update_one({"task_id": task_id}, {"$push": {"events": event}, "$set": {"updated_at": self._now()}}, upsert=True)

    def get_task(self, task_id: str) -> dict:
        return self.db.import_tasks.find_one({"task_id": task_id}, {"_id": 0}) or {}

    def source_already_imported(self, source_id: str, content_hash: str) -> bool:
        return self.db.import_tasks.find_one({
            "source_id": source_id,
            "content_hash": content_hash,
            "status": {"$in": ["completed", "partial_failed"]},
        }, {"_id": 1}) is not None

    def save_message(self, session_id: str, role: str, text: str, **fields) -> None:
        self.db.chat_message.insert_one({"session_id": session_id, "role": role, "text": text, "ts": self._now(), **fields})

    def recent_messages(self, session_id: str, limit: int = 10) -> list[dict]:
        rows = list(self.db.chat_message.find({"session_id": session_id}).sort("ts", DESCENDING).limit(limit))
        rows.reverse()
        for row in rows:
            row["_id"] = str(row["_id"])
        return rows

    def clear_history(self, session_id: str) -> int:
        return self.db.chat_message.delete_many({"session_id": session_id}).deleted_count


mongo_repository = MongoRepository()
