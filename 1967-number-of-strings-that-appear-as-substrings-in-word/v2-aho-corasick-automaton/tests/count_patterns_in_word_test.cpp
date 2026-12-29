#include "../src/count_patterns_in_word.hpp"

#include "check.hpp"

static CountPatternsInWord solution;

TEST(examples) {
    expectEqual(3, solution.numOfStrings({"a", "abc", "bc", "d"}, "abc"));
    expectEqual(2, solution.numOfStrings({"a", "b", "c"}, "aaaaabbbbb"));
    expectEqual(3, solution.numOfStrings({"a", "a", "a"}, "ab"));
    expectEqual(3, solution.numOfStrings({"he", "she", "hers", "his"}, "ushers"));
}
