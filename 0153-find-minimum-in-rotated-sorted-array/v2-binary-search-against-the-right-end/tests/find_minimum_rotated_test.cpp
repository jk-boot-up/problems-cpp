#include "../src/find_minimum_rotated.hpp"

#include "check.hpp"

static FindMinimumRotated solution;

TEST(rotated) {
    expectEqual(1, solution.findMin({3, 4, 5, 1, 2}));
    expectEqual(0, solution.findMin({4, 5, 6, 7, 0, 1, 2}));
}

TEST(notRotated) { expectEqual(11, solution.findMin({11, 13, 15, 17})); }

TEST(single) { expectEqual(5, solution.findMin({5})); }
