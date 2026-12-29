#include "../src/maximum_product_of_three.hpp"

#include "check.hpp"

static MaximumProductOfThree solution;

TEST(examples) {
    expectEqual(6, solution.maximumProduct({1, 2, 3}));
    expectEqual(24, solution.maximumProduct({1, 2, 3, 4}));
    expectEqual(-6, solution.maximumProduct({-1, -2, -3}));
    expectEqual(300, solution.maximumProduct({-10, -10, 1, 3, 2}));
}
