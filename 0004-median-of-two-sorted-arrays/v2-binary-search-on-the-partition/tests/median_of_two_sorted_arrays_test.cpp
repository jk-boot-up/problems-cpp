#include "../src/median_of_two_sorted_arrays.hpp"

#include "check.hpp"

static MedianOfTwoSortedArrays solution;

TEST(odd) { expectEqual(2.0, solution.findMedianSortedArrays({1, 3}, {2})); }

TEST(even) { expectEqual(2.5, solution.findMedianSortedArrays({1, 2}, {3, 4})); }

TEST(oneEmpty) { expectEqual(3.0, solution.findMedianSortedArrays({}, {1, 3, 5})); }

TEST(interleaved) { expectEqual(4.5, solution.findMedianSortedArrays({1, 3, 5, 7}, {2, 4, 6, 8})); }
