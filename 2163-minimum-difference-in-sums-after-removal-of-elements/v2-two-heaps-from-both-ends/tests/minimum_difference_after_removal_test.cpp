#include "../src/minimum_difference_after_removal.hpp"

#include "check.hpp"

static MinimumDifferenceAfterRemoval solution;

TEST(examples) {
    expectEqual(-1LL, solution.minimumDifference({3, 1, 2}));
    expectEqual(1LL, solution.minimumDifference({7, 9, 5, 8, 1, 3}));
    expectEqual(-18LL, solution.minimumDifference({1, 2, 3, 4, 5, 6, 7, 8, 9}));
}
