#include "../src/balanced_split.hpp"

#include "check.hpp"

static BalancedSplit solution;

TEST(examples) {
    expectEqual(4, solution.balancedStringSplit("RLRRLLRLRL"));
    expectEqual(2, solution.balancedStringSplit("RLRRRLLRLL"));
    expectEqual(1, solution.balancedStringSplit("LLLLRRRR"));
}
