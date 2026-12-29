#include "../src/longest_common_subsequence.hpp"

#include <string>

#include "check.hpp"

static LongestCommonSubsequence solution;

static void lengths(const std::string& a, const std::string& b, int expected) {
    expectEqual(expected, solution.longestCommonSubsequence(a, b));
}

TEST(lengthsTable) {
    lengths("abcde", "ace", 3);
    lengths("abc", "abc", 3);
    lengths("abc", "def", 0);
    lengths("bsbininm", "jmjkbkjkv", 1);
}
