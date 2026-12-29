#include "../src/valid_parentheses.hpp"

#include <string>

#include "check.hpp"

static ValidParentheses solution;

static void checks(const std::string& s, bool expected) { expectEqual(expected, solution.isValid(s)); }

TEST(checksTable) {
    checks("()[]{}", true);
    checks("(]", false);
    checks("([])", true);
    checks("([)]", false);
    checks("(((", false);
    checks(")", false);
    checks("{[]}", true);
}
