#include "../src/rearranging_fruits.hpp"

#include "check.hpp"

static RearrangingFruits solution;

TEST(examples) {
    expectEqual(1LL, solution.minCost({4, 2, 2, 2}, {1, 4, 1, 2}));
    expectEqual(-1LL, solution.minCost({2, 3, 4, 1}, {3, 2, 5, 1}));
    expectEqual(0LL, solution.minCost({5}, {5}));
    expectEqual(4LL, solution.minCost({1, 1, 8, 8, 9, 9}, {1, 1, 7, 7, 6, 6}));
}
