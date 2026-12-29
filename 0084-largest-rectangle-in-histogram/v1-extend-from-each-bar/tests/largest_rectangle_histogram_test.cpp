#include "../src/largest_rectangle_histogram.hpp"

#include "check.hpp"

static LargestRectangleHistogram solution;

TEST(examples) {
    expectEqual(10, solution.largestRectangleArea({2, 1, 5, 6, 2, 3}));
    expectEqual(4, solution.largestRectangleArea({2, 4}));
}

TEST(flat) { expectEqual(9, solution.largestRectangleArea({3, 3, 3})); }
