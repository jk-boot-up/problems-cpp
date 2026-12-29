#include "../src/max_dot_product.hpp"

#include "check.hpp"

static MaxDotProduct solution;

TEST(examples) {
    expectEqual(18, solution.maxDotProduct({2, 1, -2, 5}, {3, 0, -6}));
    expectEqual(21, solution.maxDotProduct({3, -2}, {2, -6, 7}));
    expectEqual(-1, solution.maxDotProduct({-1, -1}, {1, 1}));
}
