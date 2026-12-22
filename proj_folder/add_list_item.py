class ItemTracker:
    def __init__(self):
        self.items = []

    def add_item(self, item: str) -> list:
        self.items.append(item)
        return self.items