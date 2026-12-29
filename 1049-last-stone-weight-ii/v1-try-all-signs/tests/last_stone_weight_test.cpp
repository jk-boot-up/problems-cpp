#include "../src/last_stone_weight.hpp"

#include "check.hpp"

static LastStoneWeight solution;

TEST(examples) {
    expectEqual(1, solution.lastStoneWeightII({2, 7, 4, 1, 8, 1}));
    expectEqual(5, solution.lastStoneWeightII({31, 26, 33, 21, 40}));
    expectEqual(3, solution.lastStoneWeightII({3}));
    expectEqual(0, solution.lastStoneWeightII({4, 4}));
}
