#include "../src/wildcard_matching.hpp"

#include <string>

#include "check.hpp"

static WildcardMatching solution;

static void matches(const std::string& s, const std::string& p, bool expected) {
    expectEqual(expected, solution.isMatch(s, p));
}

TEST(matchesTable) {
    matches("aa", "a", false);
    matches("aa", "*", true);
    matches("cb", "?a", false);
    matches("adceb", "*a*b", true);
    matches("acdcb", "a*c?b", false);
    matches("", "*", true);
    matches("abc", "", false);
}
