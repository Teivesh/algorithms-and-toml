"""Хэш-таблица с коллизиями, которые хранятся в списках."""


class HashTable:
    def __init__(self, bucket_count=16):
        if bucket_count < 1:
            raise ValueError("Нужна хотя бы одна корзина")
        self._buckets = [[] for _ in range(bucket_count)]

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for index, (old_key, _) in enumerate(bucket):
            if old_key is key or old_key == key:
                bucket[index] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key, default=None):
        for old_key, value in self._bucket(key):
            if old_key is key or old_key == key:
                return value
        return default

    def remove(self, key):
        bucket = self._bucket(key)
        for index, (old_key, _) in enumerate(bucket):
            if old_key is key or old_key == key:
                bucket.pop(index)
                return
        raise KeyError(key)
