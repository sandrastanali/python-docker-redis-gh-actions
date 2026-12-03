"""Small Python app used to demonstrate Docker and Redis integration."""

import os
import time

import redis


def add_numbers(a: int, b: int) -> int:
    return a + b


def subtract_numbers(a: int, b: int) -> int:
    return a - b


def connect_to_redis(host: str | None = None, retries: int = 10, delay: float = 2.0):
    """Connect to Redis, retrying briefly while the service starts."""
    client = redis.Redis(
        host=host or os.getenv("REDIS_HOST", "localhost"),
        port=int(os.getenv("REDIS_PORT", "6379")),
        decode_responses=True,
        socket_connect_timeout=2,
    )
    for attempt in range(retries):
        try:
            client.ping()
            return client
        except redis.RedisError:
            if attempt == retries - 1:
                raise
            time.sleep(delay)


def main() -> None:
    print("Python Docker + Redis project")
    print("2 + 3 =", add_numbers(2, 3))

    client = connect_to_redis()
    client.set("project:status", "Connected to Redis")
    print("Redis says:", client.get("project:status"))


if __name__ == "__main__":
    main()
