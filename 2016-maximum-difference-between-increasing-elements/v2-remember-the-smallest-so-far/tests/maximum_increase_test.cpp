#include "../src/maximum_increase.hpp"

#include "check.hpp"

static MaximumIncrease solution;

TEST(examples) {
    expectEqual(4, solution.maximumDifference({7, 1, 5, 4}));
    expectEqual(-1, solution.maximumDifference({9, 4, 3, 2}));
    expectEqual(9, solution.maximumDifference({1, 5, 2, 10}));
    expectEqual(-1, solution.maximumDifference({3, 3}));
}
