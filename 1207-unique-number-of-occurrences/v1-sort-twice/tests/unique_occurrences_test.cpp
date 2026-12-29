#include "../src/unique_occurrences.hpp"

#include "check.hpp"

static UniqueOccurrences solution;

TEST(examples) {
    expectTrue(solution.uniqueOccurrences({1, 2, 2, 1, 1, 3}));
    expectFalse(solution.uniqueOccurrences({1, 2}));
    expectTrue(solution.uniqueOccurrences({-3, 0, 1, -3, 1, 1, 1, -3, 10, 0}));
}
