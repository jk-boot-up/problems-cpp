#include "../src/sorted_and_rotated.hpp"

#include "check.hpp"

static SortedAndRotated solution;

TEST(examples) {
    expectTrue(solution.check({3, 4, 5, 1, 2}));
    expectFalse(solution.check({2, 1, 3, 4}));
    expectTrue(solution.check({1, 2, 3}));
    expectTrue(solution.check({1, 1, 1}));
    expectFalse(solution.check({1, 3, 2, 4}));
}
