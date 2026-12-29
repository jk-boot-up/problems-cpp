#include "../src/koko_eating_bananas.hpp"

#include "check.hpp"

static KokoEatingBananas solution;

TEST(examples) {
    expectEqual(4, solution.minEatingSpeed({3, 6, 7, 11}, 8));
    expectEqual(30, solution.minEatingSpeed({30, 11, 23, 4, 20}, 5));
    expectEqual(23, solution.minEatingSpeed({30, 11, 23, 4, 20}, 6));
}

TEST(huge) { expectEqual(2, solution.minEatingSpeed({1000000000, 1000000000}, 1000000000)); }
