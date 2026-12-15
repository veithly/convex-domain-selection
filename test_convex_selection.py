import itertools
import random
import unittest

from convex_selection import greatest_convex


def brute(domains, strict):
    ok = []
    for values in itertools.product(*domains):
        if all(2*y + int(strict) <= x+z for x,y,z in zip(values,values[1:],values[2:])):
            ok.append(values)
    if not ok:
        return None
    answer=tuple(max(v[i] for v in ok) for i in range(len(domains)))
    assert answer in ok
    return answer


class ConvexSelectionTest(unittest.TestCase):
    def test_finite_examples(self):
        d=[[0],[1,2,4],[4,10],[7]]
        self.assertEqual(greatest_convex(d),None)
        self.assertEqual(greatest_convex(d,strict=False),(0,2,4,7))
        self.assertEqual(greatest_convex([[3,1],[3,5],[3,8]]),(3,5,8))
        self.assertIsNone(greatest_convex([[0],[1],[0]]))

    def test_empty_input_negatives_duplicates(self):
        self.assertEqual(greatest_convex([]),())
        self.assertIsNone(greatest_convex([[0],[],[0]]))
        self.assertEqual(greatest_convex((iter(x) for x in [[3,3,2],[-1,-3]])),(3,-1))
        self.assertEqual(greatest_convex([[-9],[-14,-10],[-9]]),(-9,-10,-9))
        with self.assertRaises(TypeError):
            greatest_convex([[1.0]])
        with self.assertRaises(TypeError):
            greatest_convex([[1]],strict=0)

    def test_random_exhaustive_reference(self):
        rng = random.Random(9132026)
        for _ in range(3800):
            n=rng.randrange(8)
            d=[rng.sample(range(-7,12),rng.randrange(1,5)) for _ in range(n)]
            for strict in (True,False):
                self.assertEqual(greatest_convex(d,strict=strict),brute(d,strict))

    def test_long_chain_no_recursion(self):
        n=22000
        d=[(i*i,i*i+1) for i in range(n)]
        self.assertEqual(greatest_convex(d),tuple(i*i+1 for i in range(n)))
        self.assertIsNone(greatest_convex([(0,1)]*n))
