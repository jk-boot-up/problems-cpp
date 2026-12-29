#include "../src/best_sightseeing_pair.hpp"

#include "check.hpp"

static BestSightseeingPair solution;

TEST(examples) {
    expectEqual(11, solution.maxScoreSightseeingPair({8, 1, 5, 2, 6}));
    expectEqual(2, solution.maxScoreSightseeingPair({1, 2}));
    expectEqual(13, solution.maxScoreSightseeingPair({1, 3, 5, 9, 5}));
}
