#include "../src/min_add_parentheses.hpp"

#include "check.hpp"

static MinAddParentheses solution;

TEST(examples) {
    expectEqual(1, solution.minAddToMakeValid("())"));
    expectEqual(3, solution.minAddToMakeValid("((("));
    expectEqual(4, solution.minAddToMakeValid("()))(("));
    expectEqual(0, solution.minAddToMakeValid("(())"));
}
