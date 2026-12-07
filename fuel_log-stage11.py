# === Stage 11: Теги ===
# Project: FuelLog
from collections import defaultdict


class TagManager:
    def __init__(self):
        self.fills = []
        self.tags = defaultdict(set)

    def add_tag(self, fill, tag):
        self.tags[fill].add(tag)

    def remove_tag(self, fill, tag):
        self.tags.pop(fill, None)

    def search_by_tag(self, tag):
        result = []
        for fill in self.fills:
            if tag in self.tags[fill]:
                result.append(fill)
        return result
