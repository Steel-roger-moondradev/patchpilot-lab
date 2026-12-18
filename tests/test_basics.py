from datetime import datetime
import pytest

from ministore.auth import hash_token, verify_token
from ministore.catalog import Catalog
from ministore.models import Order, OrderLine, Product
from ministore.notifications import NotificationQueue
from ministore.pagination import paginate
from ministore.pricing import subtotal, total
from ministore.validation import normalize_email, validate_quantity


def test_catalog_active_filter():
    catalog = Catalog([Product("a", "A", 10, 2), Product("b", "B", 5, 1, False)])
    assert [p.id for p in catalog.list_active()] == ["a"]


def test_pricing_happy_path():
    lines = [OrderLine("a", 2, 10.0)]
    assert subtotal(lines) == 20.0
    assert total(lines) == 23.6


def test_pagination_metadata():
    result = paginate([1, 2, 3], 1, 2)
    assert result["total"] == 3
    assert result["pages"] == 2


def test_email_normalization():
    assert normalize_email(" A@EXAMPLE.COM ") == "a@example.com"


def test_quantity_positive():
    assert validate_quantity("3") == 3


def test_token_round_trip():
    digest = hash_token("abc", "secret")
    assert verify_token("abc", digest, "secret")


def test_notification_queue():
    queue = NotificationQueue()
    queue.enqueue("a@example.com", "hello")
    assert queue.drain() == [{"recipient": "a@example.com", "message": "hello"}]
    assert queue.pending() == 0


def test_average_empty_orders():
    assert __import__("ministore.analytics", fromlist=["average_order_value"]).average_order_value([]) == 0.0
