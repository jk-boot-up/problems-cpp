#include "../src/kth_product.hpp"

#include "check.hpp"

static KthProduct solution;

TEST(examples) {
    expectEqual(8LL, solution.kthSmallestProduct({2, 5}, {3, 4}, 2));
    expectEqual(0LL, solution.kthSmallestProduct({-4, -2, 0, 3}, {2, 4}, 6));
    expectEqual(-6LL, solution.kthSmallestProduct({-2, -1, 0, 1, 2}, {-3, -1, 2, 4, 5}, 3));
    expectEqual(10000000000LL, solution.kthSmallestProduct({-100000, 100000}, {-100000, 100000}, 4));
}
