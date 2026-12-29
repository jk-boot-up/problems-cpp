#include "../src/minimum_window_substring.hpp"

#include <string>

#include "check.hpp"

static MinimumWindowSubstring solution;

static void finds(const std::string& s, const std::string& t, const std::string& expected) {
    expectEqual(expected, solution.minWindow(s, t));
}

TEST(findsTable) {
    finds("ADOBECODEBANC", "ABC", "BANC");
    finds("a", "a", "a");
    finds("a", "aa", "");
    finds("ab", "b", "b");
    finds("aaflslflsldkalskaaa", "aaa", "aaa");
}
