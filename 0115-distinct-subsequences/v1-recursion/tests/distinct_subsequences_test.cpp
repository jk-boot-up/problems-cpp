#include "../src/distinct_subsequences.hpp"

#include <string>

#include "check.hpp"

static DistinctSubsequences solution;

static void counts(const std::string& s, const std::string& t, int expected) {
    expectEqual(expected, solution.numDistinct(s, t));
}

TEST(countsTable) {
    counts("rabbbit", "rabbit", 3);
    counts("babgbag", "bag", 5);
    counts("abc", "abcd", 0);
    counts("aaa", "a", 3);
}
