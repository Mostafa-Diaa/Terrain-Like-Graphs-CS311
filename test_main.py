
import unittest
from Main import TerrainLikeGraph


class TestTerrainLikeGraph(unittest.TestCase):

    def test_x_property_true(self):
        G = TerrainLikeGraph(6)

        edges = [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 4),
            (4, 5),
            (0, 3)
        ]

        for u, v in edges:
            G.add_edge(u, v)

        self.assertTrue(G.check_x_property())

    def test_x_property_false(self):
        G = TerrainLikeGraph(6)

        edges = [
            (0, 3),
            (1, 4)
        ]

        for u, v in edges:
            G.add_edge(u, v)

        self.assertFalse(G.check_x_property())

    def test_shortest_path(self):
        G = TerrainLikeGraph(6)

        edges = [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 4),
            (4, 5),
            (0, 3)
        ]

        for u, v in edges:
            G.add_edge(u, v)

        path, distance = G.shortest_path_bfs(0, 5)

        self.assertEqual(path, [0, 3, 4, 5])
        self.assertEqual(distance, 3)


if __name__ == "__main__":
    unittest.main()
