#include "../src/hand_of_straights.hpp"

#include "check.hpp"

static HandOfStraights solution;

TEST(examples) {
    expectTrue(solution.isNStraightHand({1, 2, 3, 6, 2, 3, 4, 7, 8}, 3));
    expectFalse(solution.isNStraightHand({1, 2, 3, 4, 5}, 4));
    expectTrue(solution.isNStraightHand({8, 10, 12}, 1));
}
