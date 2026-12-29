#include "../src/three_sum_closest.hpp"

#include "check.hpp"

static ThreeSumClosest solution;

TEST(examples) {
    expectEqual(2, solution.threeSumClosest({-1, 2, 1, -4}, 1));
    expectEqual(0, solution.threeSumClosest({0, 0, 0}, 1));
    expectEqual(3, solution.threeSumClosest({1, 1, 1, 0}, 100));
}
