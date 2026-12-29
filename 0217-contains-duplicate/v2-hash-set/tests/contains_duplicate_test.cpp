#include "../src/contains_duplicate.hpp"

#include "check.hpp"

static ContainsDuplicate solution;

TEST(examples) {
    expectTrue(solution.containsDuplicate({1, 2, 3, 1}));
    expectFalse(solution.containsDuplicate({1, 2, 3, 4}));
    expectTrue(solution.containsDuplicate({1, 1, 1, 3, 3, 4, 3, 2, 4, 2}));
}

TEST(single) { expectFalse(solution.containsDuplicate({7})); }
