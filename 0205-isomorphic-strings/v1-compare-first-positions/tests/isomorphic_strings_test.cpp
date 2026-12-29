#include "../src/isomorphic_strings.hpp"

#include <string>

#include "check.hpp"

static IsomorphicStrings solution;

static void checks(const std::string& s, const std::string& t, bool expected) {
    expectEqual(expected, solution.isIsomorphic(s, t));
}

TEST(checksTable) {
    checks("egg", "add", true);
    checks("foo", "bar", false);
    checks("paper", "title", true);
    checks("badc", "baba", false);
    checks("ab", "aa", false);
}
