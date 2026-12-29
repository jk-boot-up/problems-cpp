#include "../src/shortest_subarray_at_least_k.hpp"

#include "check.hpp"

static ShortestSubarrayAtLeastK solution;

TEST(examples) {
    expectEqual(1, solution.shortestSubarray({1}, 1));
    expectEqual(-1, solution.shortestSubarray({1, 2}, 4));
    expectEqual(3, solution.shortestSubarray({2, -1, 2}, 3));
    expectEqual(2, solution.shortestSubarray({84, -37, 32, 40, 95}, 135));
    expectEqual(3, solution.shortestSubarray({84, -37, 32, 40, 95}, 167));
}
