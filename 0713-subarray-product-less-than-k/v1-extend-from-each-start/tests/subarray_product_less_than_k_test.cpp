#include "../src/subarray_product_less_than_k.hpp"

#include "check.hpp"

static SubarrayProductLessThanK solution;

TEST(examples) {
    expectEqual(8, solution.numSubarrayProductLessThanK({10, 5, 2, 6}, 100));
    expectEqual(0, solution.numSubarrayProductLessThanK({1, 2, 3}, 0));
    expectEqual(0, solution.numSubarrayProductLessThanK({1, 1, 1}, 1));
}
