#include "../src/bounded_maximum.hpp"

#include "check.hpp"

static BoundedMaximum solution;

TEST(examples) {
    expectEqual(3, solution.numSubarrayBoundedMax({2, 1, 4, 3}, 2, 3));
    expectEqual(7, solution.numSubarrayBoundedMax({2, 9, 2, 5, 6}, 2, 8));
    expectEqual(0, solution.numSubarrayBoundedMax({1, 1, 9}, 2, 8));
}
