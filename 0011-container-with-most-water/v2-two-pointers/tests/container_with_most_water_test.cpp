#include "../src/container_with_most_water.hpp"

#include "check.hpp"

static ContainerWithMostWater solution;

TEST(example1) { expectEqual(49, solution.maxArea({1, 8, 6, 2, 5, 4, 8, 3, 7})); }

TEST(twoLines) { expectEqual(1, solution.maxArea({1, 1})); }

TEST(decreasing) { expectEqual(16, solution.maxArea({4, 3, 2, 1, 4})); }
