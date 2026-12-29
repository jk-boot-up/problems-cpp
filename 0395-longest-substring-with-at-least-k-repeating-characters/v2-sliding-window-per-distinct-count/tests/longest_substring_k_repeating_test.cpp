#include "../src/longest_substring_k_repeating.hpp"

#include <string>

#include "check.hpp"

static LongestSubstringKRepeating solution;

static void longest(const std::string& s, int k, int expected) {
    expectEqual(expected, solution.longestSubstring(s, k));
}

TEST(longestTable) {
    longest("aaabb", 3, 3);
    longest("ababbc", 2, 5);
    longest("a", 2, 0);
    longest("a", 1, 1);
    longest("bbaaacbd", 3, 3);
    longest("ababacb", 3, 0);
    longest("aaabbbcdd", 3, 6);
}
