#include "../src/sum_of_subarray_ranges.hpp"

#include "check.hpp"

static SumOfSubarrayRanges solution;

TEST(examples) {
    expectEqual(4LL, solution.subArrayRanges({1, 2, 3}));
    expectEqual(4LL, solution.subArrayRanges({1, 3, 3}));
    expectEqual(59LL, solution.subArrayRanges({4, -2, -3, 4, 1}));
    expectEqual(0LL, solution.subArrayRanges({7}));
}
