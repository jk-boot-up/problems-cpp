#include "../src/repeated_string_match.hpp"

#include "check.hpp"

static RepeatedStringMatch solution;

TEST(examples) {
    expectEqual(3, solution.repeatedStringMatch("abcd", "cdabcdab"));
    expectEqual(2, solution.repeatedStringMatch("a", "aa"));
    expectEqual(-1, solution.repeatedStringMatch("abc", "wxyz"));
    expectEqual(4, solution.repeatedStringMatch("abc", "cabcabca"));
    expectEqual(1, solution.repeatedStringMatch("abc", "b"));
    expectEqual(-1, solution.repeatedStringMatch("aaab", "bb"));
}
