#include "../src/maximum_or_subsets.hpp"

#include "check.hpp"

static MaximumOrSubsets solution;

TEST(examples) {
    expectEqual(2, solution.countMaxOrSubsets({3, 1}));
    expectEqual(7, solution.countMaxOrSubsets({2, 2, 2}));
    expectEqual(6, solution.countMaxOrSubsets({3, 2, 1, 5}));
    expectEqual(1, solution.countMaxOrSubsets({4}));
}
