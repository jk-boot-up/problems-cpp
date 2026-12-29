#include "../src/burst_balloons.hpp"

#include "check.hpp"

static BurstBalloons solution;

TEST(examples) {
    expectEqual(167, solution.maxCoins({3, 1, 5, 8}));
    expectEqual(10, solution.maxCoins({1, 5}));
    expectEqual(7, solution.maxCoins({7}));
}
