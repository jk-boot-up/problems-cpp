#include "../src/lisp_expression.hpp"

#include "check.hpp"

static LispExpression solution;

TEST(examples) {
    expectEqual(14, solution.evaluate("(let x 2 (mult x (let x 3 y 4 (add x y))))"));
    expectEqual(2, solution.evaluate("(let x 3 x 2 x)"));
    expectEqual(5, solution.evaluate("(let x 1 y 2 x (add x y) (add x y))"));
    expectEqual(6, solution.evaluate("(let x 2 (add (let x 3 (let x 4 x)) x))"));
    expectEqual(4, solution.evaluate("(let a1 3 b2 (add a1 1) b2)"));
    expectEqual(-12, solution.evaluate("(mult 3 -4)"));
}
