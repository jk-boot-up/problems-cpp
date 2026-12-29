#include "../src/subarray_bitwise_ors.hpp"

#include "check.hpp"

static SubarrayBitwiseOrs solution;

TEST(examples) {
    expectEqual(1, solution.subarrayBitwiseORs({0}));
    expectEqual(3, solution.subarrayBitwiseORs({1, 1, 2}));
    expectEqual(6, solution.subarrayBitwiseORs({1, 2, 4}));
    expectEqual(6, solution.subarrayBitwiseORs({3, 8, 4}));
}
