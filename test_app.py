import unittest
from unittest.mock import MagicMock, patch

import redis

from app import add_numbers, connect_to_redis, subtract_numbers


class TestApp(unittest.TestCase):
    def test_add_numbers(self):
        self.assertEqual(add_numbers(2, 3), 5)

    def test_subtract_numbers(self):
        self.assertEqual(subtract_numbers(5, 3), 2)

    @patch("app.redis.Redis")
    def test_connect_to_redis_returns_healthy_client(self, redis_constructor):
        client = MagicMock()
        client.ping.return_value = True
        redis_constructor.return_value = client

        self.assertIs(connect_to_redis(host="redis", retries=1), client)
        client.ping.assert_called_once_with()

    @patch("app.time.sleep")
    @patch("app.redis.Redis")
    def test_connect_to_redis_retries_until_ready(self, redis_constructor, sleep):
        client = MagicMock()
        client.ping.side_effect = [redis.ConnectionError("starting"), True]
        redis_constructor.return_value = client

        self.assertIs(connect_to_redis(host="redis", retries=2, delay=0), client)
        self.assertEqual(client.ping.call_count, 2)


if __name__ == "__main__":
    unittest.main()
