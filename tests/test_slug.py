import unittest

from src.slug import slugify


class SlugifyTests(unittest.TestCase):
    def test_lowercase_output(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_non_alnum_runs_become_single_hyphen(self):
        self.assertEqual(slugify("foo   bar---baz"), "foo-bar-baz")
        self.assertEqual(slugify("a.b/c,d"), "a-b-c-d")

    def test_strip_leading_and_trailing_hyphens(self):
        self.assertEqual(slugify("---hello---"), "hello")
        self.assertEqual(slugify("  spaced  "), "spaced")

    def test_non_ascii_letters_are_separators_no_transliteration(self):
        self.assertEqual(slugify("Café"), "caf")
        self.assertEqual(slugify("naïve"), "na-ve")
        self.assertEqual(slugify("über"), "ber")

    def test_max_length_sixty_four_no_trailing_hyphen_after_trim(self):
        long_alpha = "a" * 64
        self.assertEqual(slugify(long_alpha), long_alpha)
        self.assertEqual(len(slugify(long_alpha + "x")), 64)

        padded = "a" * 62 + "-b"
        self.assertEqual(slugify(padded), "a" * 62 + "-b")
        slug = slugify(padded + "tail")
        self.assertLessEqual(len(slug), 64)
        self.assertFalse(slug.endswith("-"))

        many_a = "a" * 70
        self.assertEqual(slugify(many_a), "a" * 64)

        edge = "b" * 63 + "-c"
        self.assertEqual(slugify(edge), "b" * 63)

    def test_empty_or_no_valid_chars_returns_empty_string(self):
        self.assertEqual(slugify(""), "")
        self.assertEqual(slugify("---"), "")
        self.assertEqual(slugify("!!!"), "")
        self.assertEqual(slugify("éèê"), "")

    def test_non_ascii_that_lowercases_to_ascii_are_separators(self):
        self.assertEqual(slugify("\u212a"), "")
        self.assertEqual(slugify("a\u0130b"), "a-b")
        self.assertEqual(slugify("x\u212ay"), "x-y")
        self.assertEqual(slugify("\u0130"), "")
        self.assertEqual(slugify("Hello"), "hello")
        self.assertEqual(slugify("\u212a\u212a"), "")

    def test_non_str_raises_type_error(self):
        with self.assertRaises(TypeError):
            slugify(123)
        with self.assertRaises(TypeError):
            slugify(None)


if __name__ == "__main__":
    unittest.main()