#include "../src/minimum_arrows.hpp"

#include "check.hpp"

static MinimumArrows solution;

TEST(overlapping) { expectEqual(2, solution.findMinArrowShots({{10, 16}, {2, 8}, {1, 6}, {7, 12}})); }

TEST(disjoint) { expectEqual(4, solution.findMinArrowShots({{1, 2}, {3, 4}, {5, 6}, {7, 8}})); }

TEST(touching) { expectEqual(2, solution.findMinArrowShots({{1, 2}, {2, 3}, {3, 4}, {4, 5}})); }

TEST(extremeValues) {
    expectEqual(2, solution.findMinArrowShots({{-2147483646, -2147483645}, {2147483646, 2147483647}}));
}
