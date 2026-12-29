#include "../src/bounded_array_maximum.hpp"

#include "check.hpp"

static BoundedArrayMaximum solution;

TEST(examples) {
    expectEqual(2, solution.maxValue(4, 2, 6));
    expectEqual(3, solution.maxValue(6, 1, 10));
    expectEqual(24, solution.maxValue(1, 0, 24));
    expectEqual(7, solution.maxValue(3, 2, 18));
    expectEqual(1, solution.maxValue(5, 0, 5));
}
