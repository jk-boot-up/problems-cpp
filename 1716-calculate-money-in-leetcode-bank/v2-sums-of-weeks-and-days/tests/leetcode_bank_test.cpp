#include "../src/leetcode_bank.hpp"

#include "check.hpp"

static LeetcodeBank solution;

TEST(examples) {
    expectEqual(10, solution.totalMoney(4));
    expectEqual(37, solution.totalMoney(10));
    expectEqual(96, solution.totalMoney(20));
    expectEqual(28, solution.totalMoney(7));
}
