#include "../src/largest_at_least_twice.hpp"

#include "check.hpp"

static LargestAtLeastTwice solution;

TEST(examples) {
    expectEqual(1, solution.dominantIndex({3, 6, 1, 0}));
    expectEqual(-1, solution.dominantIndex({1, 2, 3, 4}));
    expectEqual(0, solution.dominantIndex({1, 0}));
}
