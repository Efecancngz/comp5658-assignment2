import itertools
import random
import unittest
from pathlib import Path

from genetic_algorithm import crossover, genetic_algorithm, shift_mutation
from insertion import best_insertion
from instance import read_instances
from iterated_greedy import iterated_greedy
from local_search import local_search
from main import ALGORITHMS, run_experiment
from makespan import makespan
from neh import neh

INSTANCE_DIR = Path(__file__).parent / "instances"
EXAMPLE = [[3, 2, 4], [2, 4, 1]]  # the example of Assignment 1


class SmallExample(unittest.TestCase):
    def test_makespan(self):
        self.assertEqual(makespan([0, 1, 2], EXAMPLE), 10)
        self.assertEqual(makespan([0, 2, 1], EXAMPLE), 13)

    def test_best_insertion_does_not_change_its_input(self):
        order = [1, 0]
        self.assertEqual(best_insertion(order, 2, EXAMPLE), ([1, 0, 2], 10))
        self.assertEqual(order, [1, 0])

    def test_neh(self):
        self.assertEqual(neh(EXAMPLE), ([1, 0, 2], 10))

    def test_local_search(self):
        self.assertEqual(local_search([0, 2, 1], EXAMPLE)[1], 10)


class RandomInstances(unittest.TestCase):
    def test_iterated_greedy_finds_the_optimum(self):
        for seed in range(5):
            random.seed(seed)
            p = [[random.randint(1, 99) for _ in range(6)] for _ in range(4)]
            optimum = min(makespan(o, p) for o in itertools.permutations(range(6)))
            order, value, _ = iterated_greedy(p, 2, 2.0, 0.2)
            self.assertEqual(sorted(order), list(range(6)))
            self.assertEqual(makespan(order, p), value)
            self.assertEqual(value, optimum)

    def test_genetic_algorithm_finds_the_optimum(self):
        for seed in range(5):
            random.seed(seed)
            p = [[random.randint(1, 99) for _ in range(6)] for _ in range(4)]
            optimum = min(makespan(o, p) for o in itertools.permutations(range(6)))
            order, value, _ = genetic_algorithm(p, 10, 0.8, 0.99, 0.95, 0.1, 0.2)
            self.assertEqual(sorted(order), list(range(6)))
            self.assertEqual(makespan(order, p), value)
            self.assertEqual(value, optimum)


class GeneticOperators(unittest.TestCase):
    def test_crossover(self):
        parent1, parent2 = [0, 1, 2, 3, 4], [4, 3, 2, 1, 0]
        # One possible child for each cut: front of parent1, rest as in parent2.
        children = [[0, 4, 3, 2, 1], [0, 1, 4, 3, 2], [0, 1, 2, 4, 3], [0, 1, 2, 3, 4]]
        for seed in range(20):
            random.seed(seed)
            self.assertIn(crossover(parent1, parent2), children)

    def test_mutation_keeps_every_job_and_its_input(self):
        order = [3, 1, 0, 2]
        for seed in range(20):
            random.seed(seed)
            self.assertEqual(sorted(shift_mutation(order)), [0, 1, 2, 3])
        self.assertEqual(order, [3, 1, 0, 2])


class Experiment(unittest.TestCase):
    def test_every_algorithm_returns_a_valid_result(self):
        random.seed(0)
        p = [[random.randint(1, 99) for _ in range(6)] for _ in range(4)]
        optimum = min(makespan(o, p) for o in itertools.permutations(range(6)))
        for label, algorithm in ALGORITHMS:
            with self.subTest(label):
                best, average, _, _ = run_experiment(algorithm, p, 0.02)
                self.assertGreaterEqual(best, optimum)
                self.assertGreaterEqual(average, best)

    def test_wrong_results_are_rejected(self):
        def wrong_value(p, time_limit):
            return [0, 1, 2], 5, 0.0

        def missing_job(p, time_limit):
            return [0, 1], 9, 0.0

        for algorithm in (wrong_value, missing_job):
            with self.assertRaises(ValueError):
                run_experiment(algorithm, EXAMPLE, 0.02)


class TaillardFiles(unittest.TestCase):
    def test_every_file_is_read(self):
        for path in INSTANCE_DIR.glob("*.txt"):
            self.assertEqual(len(read_instances(path)), 10, path.name)

    def test_first_instance(self):
        first = read_instances(INSTANCE_DIR / "tai20_5.txt")[0]
        self.assertEqual((first["n"], first["m"], first["upper"]), (20, 5, 1278))
        self.assertEqual(first["p"][0][:3], [54, 83, 15])
        self.assertEqual(neh(first["p"])[1], 1286)


if __name__ == "__main__":
    unittest.main()
