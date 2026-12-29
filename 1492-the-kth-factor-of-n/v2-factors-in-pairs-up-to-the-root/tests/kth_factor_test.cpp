#include "../src/kth_factor.hpp"

#include "check.hpp"

static KthFactor solution;

TEST(examples) {
    expectEqual(3, solution.kthFactor(12, 3));
    expectEqual(7, solution.kthFactor(7, 2));
    expectEqual(-1, solution.kthFactor(4, 4));
    expectEqual(1, solution.kthFactor(1, 1));
    expectEqual(4, solution.kthFactor(16, 3));
    expectEqual(1000, solution.kthFactor(1000, 16));
    expectEqual(12, solution.kthFactor(12, 6));
}
