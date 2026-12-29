#include "../src/arranging_coins.hpp"

#include "check.hpp"

static ArrangingCoins solution;

TEST(examples) {
    expectEqual(2, solution.arrangeCoins(5));
    expectEqual(3, solution.arrangeCoins(8));
    expectEqual(1, solution.arrangeCoins(1));
    expectEqual(65535, solution.arrangeCoins(2147483647));
    expectEqual(4, solution.arrangeCoins(10));
}
