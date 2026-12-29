#include "../src/increasing_triplet.hpp"

#include "check.hpp"

static IncreasingTriplet solution;

TEST(examples) {
    expectTrue(solution.increasingTriplet({1, 2, 3, 4, 5}));
    expectFalse(solution.increasingTriplet({5, 4, 3, 2, 1}));
    expectTrue(solution.increasingTriplet({2, 1, 5, 0, 4, 6}));
}
