#include "../src/min_increments_on_subarrays.hpp"

#include "check.hpp"

static MinIncrementsOnSubarrays solution;

TEST(examples) {
    expectEqual(3, solution.minNumberOperations({1, 2, 3, 2, 1}));
    expectEqual(4, solution.minNumberOperations({3, 1, 1, 2}));
    expectEqual(7, solution.minNumberOperations({3, 1, 5, 4, 2}));
    expectEqual(1, solution.minNumberOperations({1, 1, 1, 1}));
}
