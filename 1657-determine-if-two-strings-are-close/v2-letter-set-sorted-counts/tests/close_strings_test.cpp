#include "../src/close_strings.hpp"

#include <string>

#include "check.hpp"

static CloseStrings solution;

static void checks(const std::string& a, const std::string& b, bool expected) {
    expectEqual(expected, solution.closeStrings(a, b));
}

TEST(checksTable) {
    checks("abc", "bca", true);
    checks("a", "aa", false);
    checks("cabbba", "abbccc", true);
    checks("uau", "ssx", false);
}
