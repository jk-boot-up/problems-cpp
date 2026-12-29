#include "../src/longest_valid_parentheses.hpp"

#include <string>

#include "check.hpp"

static LongestValidParentheses solution;

static void lengths(const std::string& s, int expected) { expectEqual(expected, solution.longestValidParentheses(s)); }

TEST(lengthsTable) {
    lengths("(()", 2);
    lengths(")()())", 4);
    lengths("", 0);
    lengths("()(()", 2);
    lengths("()(())", 6);
}
