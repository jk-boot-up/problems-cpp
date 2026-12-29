#include "../src/minimum_equal_sum.hpp"

#include "check.hpp"

static MinimumEqualSum solution;

TEST(examples) {
    expectEqual(12LL, solution.minSum({3, 2, 0, 1, 0}, {6, 5, 0}));
    expectEqual(-1LL, solution.minSum({2, 0, 2, 0}, {1, 4}));
    expectEqual(5LL, solution.minSum({1, 4}, {5}));
    expectEqual(8LL, solution.minSum({0, 1}, {8}));
}
