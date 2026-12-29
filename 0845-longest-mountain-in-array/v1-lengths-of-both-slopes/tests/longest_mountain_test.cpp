#include "../src/longest_mountain.hpp"

#include "check.hpp"

static LongestMountain solution;

TEST(examples) {
    expectEqual(5, solution.longestMountain({2, 1, 4, 7, 3, 2, 5}));
    expectEqual(0, solution.longestMountain({2, 2, 2}));
    expectEqual(0, solution.longestMountain({1, 2, 3}));
    expectEqual(3, solution.longestMountain({0, 1, 0, 1, 0}));
}
