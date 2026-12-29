#include "../src/smallest_or_subarrays.hpp"

#include "check.hpp"

static SmallestOrSubarrays solution;

TEST(examples) {
    expectEqual({3, 3, 2, 2, 1}, solution.smallestSubarrays({1, 0, 2, 1, 3}));
    expectEqual({2, 1}, solution.smallestSubarrays({1, 2}));
    expectEqual({1, 1}, solution.smallestSubarrays({0, 0}));
}
