#include "../src/valid_mountain.hpp"

#include "check.hpp"

static ValidMountain solution;

TEST(examples) {
    expectFalse(solution.validMountainArray({2, 1}));
    expectFalse(solution.validMountainArray({3, 5, 5}));
    expectTrue(solution.validMountainArray({0, 3, 2, 1}));
    expectFalse(solution.validMountainArray({1, 2, 3}));
    expectFalse(solution.validMountainArray({5}));
    expectFalse(solution.validMountainArray({1, 3, 2, 4, 1}));
}
