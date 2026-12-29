#include "../src/maximum_at_least_k.hpp"

#include "check.hpp"

static MaximumAtLeastK solution;

TEST(examples) {
    expectEqual(6LL, solution.countSubarrays({1, 3, 2, 3, 3}, 2));
    expectEqual(0LL, solution.countSubarrays({1, 4, 2, 1}, 3));
    expectEqual(6LL, solution.countSubarrays({5, 5, 5}, 1));
}
