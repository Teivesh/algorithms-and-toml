import tempfile
import unittest
from pathlib import Path

from algorithms_and_toml.structures.graph import Graph
from algorithms_and_toml.structures.hash_table import HashTable
from algorithms_and_toml.structures.lru_cache import LRUCache


class GraphTests(unittest.TestCase):
    def test_representations_and_dot(self):
        graph = Graph(4)
        graph.add_edge(0, 2)
        graph.add_edge(2, 1)
        graph.add_edge(2, 0)
        self.assertEqual(graph.edge_list(), [(0, 2), (1, 2)])
        self.assertEqual(graph.adjacency_list(), [[2], [2], [0, 1], []])
        self.assertEqual(graph.adjacency_matrix(), [
            [0, 0, 1, 0], [0, 0, 1, 0], [1, 1, 0, 0], [0, 0, 0, 0],
        ])
        self.assertEqual(graph.incidence_matrix(), [[1, 0], [0, 1], [1, 1], [0, 0]])
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "graph.dot"
            graph.save_dot(output)
            self.assertEqual(output.read_text(encoding="utf-8").splitlines(), [
                "graph G {", "    0;", "    1;", "    2;", "    3;",
                "    0 -- 2;", "    1 -- 2;", "}",
            ])


class HashTableTests(unittest.TestCase):
    def test_collision_update_and_removal(self):
        table = HashTable(1)
        table.put("red", 1)
        table.put("blue", 2)
        table.put("red", 3)
        self.assertEqual(table.get("red"), 3)
        table.remove("red")
        self.assertEqual(table.get("red", -1), -1)
        self.assertEqual(table.get("blue"), 2)
        with self.assertRaises(KeyError):
            table.remove("red")


class LRUCacheTests(unittest.TestCase):
    def test_read_and_update_change_eviction_order(self):
        cache = LRUCache(2)
        cache.put(1, "one")
        cache.put(2, "two")
        self.assertEqual(cache.get(1), "one")
        cache.put(3, "three")
        self.assertIsNone(cache.get(2))
        cache.put(1, "updated")
        cache.put(4, "four")
        self.assertIsNone(cache.get(3))
        self.assertEqual(cache.get(1), "updated")

    def test_zero_and_negative_capacity(self):
        cache = LRUCache(0)
        cache.put(1, "one")
        self.assertIsNone(cache.get(1))
        with self.assertRaises(ValueError):
            LRUCache(-1)
