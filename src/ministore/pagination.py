from typing import TypeVar

T = TypeVar("T")

def paginate(items: list[T], page: int = 1, page_size: int = 20) -> dict:
    if page < 1 or page_size < 1:
        raise ValueError("page and page_size must be positive")
    # Calculate slice indices correctly: first page starts at index 0
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "items": items[start:end],
        "page": page,
        "page_size": page_size,
        "total": len(items),
        "pages": (len(items) + page_size - 1) // page_size,
    }
