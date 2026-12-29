#include "../src/sell_colored_balls.hpp"

#include "check.hpp"

static SellColoredBalls solution;

TEST(examples) {
    expectEqual(14, solution.maxProfit({2, 5}, 4));
    expectEqual(19, solution.maxProfit({3, 5}, 6));
    expectEqual(110, solution.maxProfit({2, 8, 4, 10, 6}, 20));
    expectEqual(21, solution.maxProfit({1000000000}, 1000000000));
    expectEqual(373219333, solution.maxProfit({497978859, 167261111, 483575207, 591815159}, 836556809));
}
