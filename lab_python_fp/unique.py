"""Итератор, который пропускает уже встречавшиеся значения."""


class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get("ignore_case", False)
        self.seen = set()

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            value = item.lower() if self.ignore_case and isinstance(item, str) else item
            if value not in self.seen:
                self.seen.add(value)
                return item
        raise StopIteration


if __name__ == "__main__":
    data = ["a", "A", "b", "B", "a"]
    print(list(Unique(data)))
    print(list(Unique(data, ignore_case=True)))
