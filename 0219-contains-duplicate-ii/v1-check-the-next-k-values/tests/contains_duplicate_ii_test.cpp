#include "../src/contains_duplicate_ii.hpp"

#include "check.hpp"

static ContainsDuplicateII solution;

TEST(farApartButWithinK) { expectTrue(solution.containsNearbyDuplicate({1, 2, 3, 1}, 3)); }

TEST(adjacent) { expectTrue(solution.containsNearbyDuplicate({1, 0, 1, 1}, 1)); }

TEST(tooFar) { expectFalse(solution.containsNearbyDuplicate({1, 2, 3, 1, 2, 3}, 2)); }
