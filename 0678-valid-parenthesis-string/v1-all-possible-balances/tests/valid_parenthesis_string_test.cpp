#include "../src/valid_parenthesis_string.hpp"

#include <string>

#include "check.hpp"

static ValidParenthesisString solution;

static void checks(const std::string& s, bool expected) { expectEqual(expected, solution.checkValidString(s)); }

TEST(checksTable) {
    checks("()", true);
    checks("(*)", true);
    checks("(*))", true);
    checks(")(", false);
    checks("((*", false);
    checks("*", true);
}
