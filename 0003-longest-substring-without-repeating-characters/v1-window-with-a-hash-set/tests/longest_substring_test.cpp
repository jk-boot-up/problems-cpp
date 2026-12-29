#include "../src/longest_substring.hpp"

#include <string>

#include "check.hpp"

static LongestSubstring solution;

static void finds(const std::string& s, int expected) { expectEqual(expected, solution.lengthOfLongestSubstring(s)); }

TEST(findsTable) {
    finds("abcabcbb", 3);
    finds("bbbbb", 1);
    finds("pwwkew", 3);
    finds("abba", 2);
    finds("dvdf", 3);
}

TEST(empty) { expectEqual(0, solution.lengthOfLongestSubstring("")); }
