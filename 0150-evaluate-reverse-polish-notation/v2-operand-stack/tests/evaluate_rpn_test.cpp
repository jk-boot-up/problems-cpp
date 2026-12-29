#include "../src/evaluate_rpn.hpp"

#include "check.hpp"

static EvaluateRPN solution;

TEST(simple) { expectEqual(9, solution.evalRPN({"2", "1", "+", "3", "*"})); }

TEST(division) { expectEqual(6, solution.evalRPN({"4", "13", "5", "/", "+"})); }

TEST(longer) {
    expectEqual(22, solution.evalRPN({"10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"}));
}
