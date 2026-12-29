#include "../src/couples_holding_hands.hpp"

#include "check.hpp"

static CouplesHoldingHands solution;

TEST(examples) {
    expectEqual(1, solution.minSwapsCouples({0, 2, 1, 3}));
    expectEqual(0, solution.minSwapsCouples({3, 2, 0, 1}));
    expectEqual(2, solution.minSwapsCouples({0, 2, 4, 1, 3, 5}));
}
