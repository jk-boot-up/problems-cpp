#include "../src/find_minimum_rotated_ii.hpp"

#include "check.hpp"

static FindMinimumRotatedII solution;

TEST(examples) {
    expectEqual(1, solution.findMin({1, 3, 5}));
    expectEqual(0, solution.findMin({2, 2, 2, 0, 1}));
    expectEqual(1, solution.findMin({3, 1, 3}));
    expectEqual(1, solution.findMin({1, 1, 1, 1}));
}
