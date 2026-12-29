#include "../src/maximum_circular_subarray.hpp"

#include "check.hpp"

static MaximumCircularSubarray solution;

TEST(finds) {
    expectEqual(3, solution.maxSubarraySumCircular({1, -2, 3, -2}));
    expectEqual(10, solution.maxSubarraySumCircular({5, -3, 5}));
    expectEqual(-2, solution.maxSubarraySumCircular({-3, -2, -3}));
    expectEqual(4, solution.maxSubarraySumCircular({3, -1, 2, -1}));
    expectEqual(-2, solution.maxSubarraySumCircular({-2}));
}
