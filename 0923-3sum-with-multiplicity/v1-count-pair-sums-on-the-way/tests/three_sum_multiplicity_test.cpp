#include "../src/three_sum_multiplicity.hpp"

#include "check.hpp"

static ThreeSumMultiplicity solution;

TEST(examples) {
    expectEqual(20, solution.threeSumMulti({1, 1, 2, 2, 3, 3, 4, 4, 5, 5}, 8));
    expectEqual(12, solution.threeSumMulti({1, 1, 2, 2, 2, 2}, 5));
    expectEqual(1, solution.threeSumMulti({2, 1, 3}, 6));
    expectEqual(4, solution.threeSumMulti({0, 0, 0, 0}, 0));
}
