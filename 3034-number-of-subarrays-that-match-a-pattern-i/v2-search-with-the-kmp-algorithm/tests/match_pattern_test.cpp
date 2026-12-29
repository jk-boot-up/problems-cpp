#include "../src/match_pattern.hpp"

#include "check.hpp"

static MatchPattern solution;

TEST(examples) {
    expectEqual(4, solution.countMatchingSubarrays({1, 2, 3, 4, 5, 6}, {1, 1}));
    expectEqual(2, solution.countMatchingSubarrays({1, 4, 4, 1, 3, 5, 5, 3}, {1, 0, -1}));
    expectEqual(2, solution.countMatchingSubarrays({3, 3, 2, 2}, {0}));
}
