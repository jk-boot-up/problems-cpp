#include "../src/odd_string.hpp"

#include "check.hpp"

static OddString solution;

TEST(examples) {
    expectEqual("abc", solution.oddString({"adc", "wzy", "abc"}));
    expectEqual("bob", solution.oddString({"aaa", "bob", "ccc", "ddd"}));
    expectEqual("ba", solution.oddString({"ba", "ab", "cd"}));
}
