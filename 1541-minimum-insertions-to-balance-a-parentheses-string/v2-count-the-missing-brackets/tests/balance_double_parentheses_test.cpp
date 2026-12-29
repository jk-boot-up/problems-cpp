#include "../src/balance_double_parentheses.hpp"

#include "check.hpp"

static BalanceDoubleParentheses solution;

TEST(examples) {
    expectEqual(1, solution.minInsertions("(()))"));
    expectEqual(0, solution.minInsertions("())"));
    expectEqual(3, solution.minInsertions("))())("));
    expectEqual(5, solution.minInsertions(")))))))"));
}
