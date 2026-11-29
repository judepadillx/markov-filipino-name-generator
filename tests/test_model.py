# tests/test_model.py
import unittest

from markov_chain.model import MarkovChain


NAMES = ["ana", "anna", "ani"]


def trained(names, k=1):
    model = MarkovChain(k, 42)
    model.train(names)
    return model


def counts_of(model):
    """Return learned counts as plain dicts: {context: {letter: count}}."""
    return {
        context: {letter: data.occurence for letter,
                  data in ctx.next_letters.items()}
        for context, ctx in model.contexts.items()
    }


class TestInvalidK(unittest.TestCase):
    def test_rejects_k_below_one(self):
        for bad_k in (0, -1):
            with self.subTest(k=bad_k):
                with self.assertRaises(ValueError):
                    MarkovChain(bad_k, 42)

    def test_rejects_non_integer_k(self):
        for bad_k in (2.5, "2", None):
            with self.subTest(k=bad_k):
                with self.assertRaises(TypeError):
                    MarkovChain(bad_k, 42)


class TestGenerateBeforeTraining(unittest.TestCase):
    def test_raises_clear_error_when_model_is_untrained(self):
        model = MarkovChain(1, 42)

        with self.assertRaises(RuntimeError):
            model.generate_name()


def probabilities_of(model):
    """Return learned probabilities as plain dicts: {context: {letter: p}}."""
    return {
        context: {letter: data.probability for letter,
                  data in ctx.next_letters.items()}
        for context, ctx in model.contexts.items()
    }


class TestTrainingCounts(unittest.TestCase):
    def test_counts_match_hand_calculation(self):
        expected = {
            "^": {"a": 3},
            "a": {"n": 3, "$": 2},
            "n": {"a": 2, "n": 1, "i": 1},
            "i": {"$": 1},
        }
        self.assertEqual(counts_of(trained(NAMES)), expected)

    def test_context_total_equals_sum_of_letter_counts(self):
        for context, data in trained(NAMES).contexts.items():
            with self.subTest(context=context):
                letter_total = sum(
                    l.occurence for l in data.next_letters.values())
                self.assertEqual(data.occurence, letter_total)


class TestTrainingProbabilities(unittest.TestCase):
    def test_probabilities_match_hand_calculation(self):
        letters = trained(NAMES).contexts["a"].next_letters
        self.assertAlmostEqual(letters["n"].probability, 0.6)
        self.assertAlmostEqual(letters["$"].probability, 0.4)

    def test_probabilities_sum_to_one_in_every_context(self):
        for context, data in trained(NAMES).contexts.items():
            with self.subTest(context=context):
                total = sum(l.probability for l in data.next_letters.values())
                self.assertAlmostEqual(total, 1.0)


class TestTrainingContexts(unittest.TestCase):
    def test_end_marker_is_never_a_context(self):
        self.assertNotIn("$", trained(NAMES).contexts)

    def test_every_context_has_length_k(self):
        for k in (1, 2, 3):
            with self.subTest(k=k):
                contexts = trained(NAMES, k).contexts
                self.assertTrue(all(len(c) == k for c in contexts))

    def test_k2_single_name(self):
        expected = {
            "^^": {"a": 1},
            "^a": {"n": 1},
            "an": {"a": 1},
            "na": {"$": 1},
        }
        self.assertEqual(counts_of(trained(["ana"], k=2)), expected)

    def test_name_shorter_than_k_still_trains_because_of_padding(self):
        expected = {"^^^": {"a": 1}, "^^a": {"$": 1}}
        self.assertEqual(counts_of(trained(["a"], k=3)), expected)

    def test_empty_list_learns_nothing(self):
        self.assertEqual(trained([]).contexts, {})


class TestTrainingAccumulation(unittest.TestCase):
    def test_two_batches_equal_one_batch(self):
        one_batch = trained(NAMES)

        two_batches = trained(NAMES[:1])
        two_batches.train(NAMES[1:])

        self.assertEqual(counts_of(two_batches), counts_of(one_batch))
        self.assertEqual(probabilities_of(two_batches),
                         probabilities_of(one_batch))


if __name__ == "__main__":
    unittest.main()
