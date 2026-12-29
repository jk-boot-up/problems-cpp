#include "../src/maximum_product_subarray.hpp"

#include "check.hpp"

static MaximumProductSubarray solution;

TEST(examples) {
    expectEqual(6, solution.maxProduct({2, 3, -2, 4}));
    expectEqual(0, solution.maxProduct({-2, 0, -1}));
    expectEqual(24, solution.maxProduct({-2, 3, -4}));
}

TEST(single) { expectEqual(-3, solution.maxProduct({-3})); }
