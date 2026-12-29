#include "../src/remove_conflicting_pair.hpp"

#include "check.hpp"

static RemoveConflictingPair solution;

TEST(examples) {
    expectEqual(9LL, solution.maxSubarrays(4, {{2, 3}, {1, 4}}));
    expectEqual(12LL, solution.maxSubarrays(5, {{1, 2}, {2, 5}, {3, 5}}));
    expectEqual(3LL, solution.maxSubarrays(2, {{2, 1}}));
}
