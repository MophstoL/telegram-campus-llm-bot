import redis
import os
from dotenv import load_dotenv

load_dotenv()

class RedisDB:
    def __init__(self):
        self.conn = redis.Redis(
            host=os.getenv("REDIS_HOST"),
            port=int(os.getenv("REDIS_PORT")),
            decode_responses=True,
            socket_timeout=5
        )

    def log_user(self, user_id, username):
        key = f"user:{user_id}"
        self.conn.hset(key, mapping={
            "username": username,
            "chat_count": self.conn.hget(key, "chat_count") or 0
        })
        self.conn.hincrby(key, "chat_count", 1)

    def get_usage(self, user_id):
        return self.conn.hget(f"user:{user_id}", "chat_count") or 0