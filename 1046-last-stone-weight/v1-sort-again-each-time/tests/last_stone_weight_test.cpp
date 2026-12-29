#include "../src/last_stone_weight.hpp"

#include "check.hpp"

static LastStoneWeight solution;

TEST(examples) {
    expectEqual(1, solution.lastStoneWeight({2, 7, 4, 1, 8, 1}));
    expectEqual(1, solution.lastStoneWeight({1}));
    expectEqual(0, solution.lastStoneWeight({3, 3}));
}
