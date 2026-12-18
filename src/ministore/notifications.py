class NotificationQueue:
    def __init__(self):
        self._messages = []

    def enqueue(self, recipient: str, message: str) -> int:
        if not recipient or not message:
            raise ValueError("recipient and message are required")
        self._messages.append({"recipient": recipient, "message": message})
        return len(self._messages)

    def drain(self, limit: int | None = None) -> list[dict]:
        if limit is None:
            limit = len(self._messages)
        batch = self._messages[:limit]
        self._messages = self._messages[limit:]
        return batch

    def pending(self) -> int:
        return len(self._messages)
