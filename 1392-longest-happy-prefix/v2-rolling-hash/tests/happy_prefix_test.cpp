#include "../src/happy_prefix.hpp"

#include "check.hpp"

static HappyPrefix solution;

TEST(examples) {
    expectEqual("l", solution.longestPrefix("level"));
    expectEqual("abab", solution.longestPrefix("ababab"));
    expectEqual("", solution.longestPrefix("a"));
    expectEqual("aabaa", solution.longestPrefix("aabaabaa"));
}
