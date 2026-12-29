#include "../src/sum_subarray_mins.hpp"

#include "check.hpp"

static SumSubarrayMins solution;

TEST(examples) {
    expectEqual(17, solution.sumSubarrayMins({3, 1, 2, 4}));
    expectEqual(444, solution.sumSubarrayMins({11, 81, 94, 43, 3}));
    expectEqual(12, solution.sumSubarrayMins({2, 2, 2}));
    expectEqual(5, solution.sumSubarrayMins({5}));
}
