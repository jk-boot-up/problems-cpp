#include "../src/max_product_word_lengths.hpp"

#include "check.hpp"

static MaxProductWordLengths solution;

TEST(examples) {
    expectEqual(16, solution.maxProduct({"abcw", "baz", "foo", "bar", "xtfn", "abcdef"}));
    expectEqual(4, solution.maxProduct({"a", "ab", "abc", "d", "cd", "bcd", "abcd"}));
    expectEqual(0, solution.maxProduct({"a", "aa", "aaa", "aaaa"}));
}
