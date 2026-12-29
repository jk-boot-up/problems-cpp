#include "../src/product_except_self.hpp"

#include "check.hpp"

static ProductExceptSelf solution;

TEST(example1) { expectEqual({24, 12, 8, 6}, solution.productExceptSelf({1, 2, 3, 4})); }

TEST(withZero) { expectEqual({0, 0, 9, 0, 0}, solution.productExceptSelf({-1, 1, 0, -3, 3})); }

TEST(twoElements) { expectEqual({3, 2}, solution.productExceptSelf({2, 3})); }
