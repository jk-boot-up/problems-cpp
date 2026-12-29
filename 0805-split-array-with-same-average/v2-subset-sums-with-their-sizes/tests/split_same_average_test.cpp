#include "../src/split_same_average.hpp"

#include "check.hpp"

static SplitSameAverage solution;

TEST(examples) {
    expectTrue(solution.splitArraySameAverage({1, 2, 3, 4, 5, 6, 7, 8}));
    expectFalse(solution.splitArraySameAverage({3, 1}));
    expectFalse(solution.splitArraySameAverage({5}));
    expectTrue(solution.splitArraySameAverage({5, 3, 11, 19, 2}));
    expectFalse(solution.splitArraySameAverage({0, 0, 1}));
    expectTrue(solution.splitArraySameAverage({0, 0}));
}
