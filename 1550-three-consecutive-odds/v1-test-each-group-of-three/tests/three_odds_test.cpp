#include "../src/three_odds.hpp"

#include "check.hpp"

static ThreeOdds solution;

TEST(examples) {
    expectFalse(solution.threeConsecutiveOdds({2, 6, 4, 1}));
    expectTrue(solution.threeConsecutiveOdds({1, 2, 34, 3, 4, 5, 7, 23, 12}));
    expectFalse(solution.threeConsecutiveOdds({1, 1}));
}
