#include "../src/last_substring.hpp"

#include "check.hpp"

static LastSubstring solution;

TEST(examples) {
    expectEqual("bab", solution.lastSubstring("abab"));
    expectEqual("tcode", solution.lastSubstring("leetcode"));
    expectEqual("zz", solution.lastSubstring("azbzz"));
    expectEqual("aaaa", solution.lastSubstring("aaaa"));
    expectEqual("cb", solution.lastSubstring("cacacb"));
}
