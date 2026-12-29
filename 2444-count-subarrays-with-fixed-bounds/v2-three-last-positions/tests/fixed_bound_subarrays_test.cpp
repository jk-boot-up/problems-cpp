#include "../src/fixed_bound_subarrays.hpp"

#include "check.hpp"

static FixedBoundSubarrays solution;

TEST(examples) {
    expectEqual(2LL, solution.countSubarrays({1, 3, 5, 2, 7, 5}, 1, 5));
    expectEqual(10LL, solution.countSubarrays({1, 1, 1, 1}, 1, 1));
    expectEqual(0LL, solution.countSubarrays({4, 3}, 3, 5));
    expectEqual(4LL, solution.countSubarrays({2, 1, 5, 3}, 1, 5));
}
