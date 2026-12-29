#include "../src/parentheses_can_be_valid.hpp"

#include "check.hpp"

static ParenthesesCanBeValid solution;

TEST(examples) {
    expectTrue(solution.canBeValid("))()))", "010100"));
    expectTrue(solution.canBeValid("()()", "0000"));
    expectFalse(solution.canBeValid(")", "0"));
    expectTrue(solution.canBeValid("(((())(((())", "111111010111"));
    expectFalse(solution.canBeValid("))", "11"));
    expectFalse(solution.canBeValid("((", "11"));
}
