#include "../src/shortest_unsorted_subarray.hpp"

#include "check.hpp"

static ShortestUnsortedSubarray solution;

TEST(examples) {
    expectEqual(5, solution.findUnsortedSubarray({2, 6, 4, 8, 10, 9, 15}));
    expectEqual(0, solution.findUnsortedSubarray({1, 2, 3, 4}));
    expectEqual(0, solution.findUnsortedSubarray({1}));
    expectEqual(4, solution.findUnsortedSubarray({1, 3, 2, 2, 2}));
    expectEqual(2, solution.findUnsortedSubarray({2, 1}));
    expectEqual(0, solution.findUnsortedSubarray({2, 2, 2}));
}
