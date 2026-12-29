#include "../src/shortest_subarray_to_remove.hpp"

#include "check.hpp"

static ShortestSubarrayToRemove solution;

TEST(examples) {
    expectEqual(3, solution.findLengthOfShortestSubarray({1, 2, 3, 10, 4, 2, 3, 5}));
    expectEqual(4, solution.findLengthOfShortestSubarray({5, 4, 3, 2, 1}));
    expectEqual(0, solution.findLengthOfShortestSubarray({1, 2, 3}));
    expectEqual(1, solution.findLengthOfShortestSubarray({1, 3, 2, 4}));
    expectEqual(0, solution.findLengthOfShortestSubarray({7}));
}
