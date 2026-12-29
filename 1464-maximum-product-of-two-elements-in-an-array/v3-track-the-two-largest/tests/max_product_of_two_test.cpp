#include "../src/max_product_of_two.hpp"

#include "check.hpp"

static MaxProductOfTwo solution;

TEST(examples) {
    expectEqual(12, solution.maxProduct({3, 4, 5, 2}));
    expectEqual(16, solution.maxProduct({1, 5, 4, 5}));
    expectEqual(12, solution.maxProduct({3, 7}));
    expectEqual(0, solution.maxProduct({1, 1}));
}
