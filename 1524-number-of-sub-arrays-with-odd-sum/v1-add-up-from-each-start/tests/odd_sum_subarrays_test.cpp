#include "../src/odd_sum_subarrays.hpp"

#include "check.hpp"

static OddSumSubarrays solution;

TEST(examples) {
    expectEqual(4, solution.numOfSubarrays({1, 3, 5}));
    expectEqual(0, solution.numOfSubarrays({2, 4, 6}));
    expectEqual(16, solution.numOfSubarrays({1, 2, 3, 4, 5, 6, 7}));
}
