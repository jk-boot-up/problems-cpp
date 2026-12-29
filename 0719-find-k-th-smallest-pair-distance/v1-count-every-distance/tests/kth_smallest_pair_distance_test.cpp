#include "../src/kth_smallest_pair_distance.hpp"

#include "check.hpp"

static KthSmallestPairDistance solution;

TEST(examples) {
    expectEqual(0, solution.smallestDistancePair({1, 3, 1}, 1));
    expectEqual(0, solution.smallestDistancePair({1, 1, 1}, 2));
    expectEqual(5, solution.smallestDistancePair({1, 6, 1}, 3));
    expectEqual(3, solution.smallestDistancePair({9, 1, 4, 12, 6}, 4));
}
