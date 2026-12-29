#include "../src/contains_duplicate_iii.hpp"

#include <climits>

#include "check.hpp"

static ContainsDuplicateIII solution;

TEST(examples) {
    expectTrue(solution.containsNearbyAlmostDuplicate({1, 2, 3, 1}, 3, 0));
    expectFalse(solution.containsNearbyAlmostDuplicate({1, 5, 9, 1, 5, 9}, 2, 3));
    expectTrue(solution.containsNearbyAlmostDuplicate({1, 0, 1, 1}, 1, 2));
}

TEST(negativesAndExtremes) {
    expectFalse(solution.containsNearbyAlmostDuplicate({-3, 3}, 2, 4));
    expectTrue(solution.containsNearbyAlmostDuplicate({-3, 3}, 2, 6));
    expectFalse(solution.containsNearbyAlmostDuplicate({INT_MIN, INT_MAX}, 1, INT_MAX));
    expectTrue(solution.containsNearbyAlmostDuplicate({-1, -1}, 1, 0));
}

TEST(windowLimit) {
    expectFalse(solution.containsNearbyAlmostDuplicate({1, 2, 3, 1}, 2, 0));
    expectTrue(solution.containsNearbyAlmostDuplicate({8, 7, 15, 1, 6, 1, 9, 15}, 1, 3));
}
