#include "../src/remove_outer_parentheses.hpp"

#include "check.hpp"

static RemoveOuterParentheses solution;

TEST(examples) {
    expectEqual("()()()", solution.removeOuterParentheses("(()())(())"));
    expectEqual("()()()()(())", solution.removeOuterParentheses("(()())(())(()(()))"));
    expectEqual("", solution.removeOuterParentheses("()()"));
}
