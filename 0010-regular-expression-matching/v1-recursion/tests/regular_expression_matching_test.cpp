#include "../src/regular_expression_matching.hpp"

#include <string>

#include "check.hpp"

static RegularExpressionMatching solution;

static void matches(const std::string& s, const std::string& p, bool expected) {
    expectEqual(expected, solution.isMatch(s, p));
}

TEST(matchesTable) {
    matches("aa", "a", false);
    matches("aa", "a*", true);
    matches("ab", ".*", true);
    matches("aab", "c*a*b", true);
    matches("mississippi", "mis*is*p*.", false);
    matches("ab", ".*c", false);
}
