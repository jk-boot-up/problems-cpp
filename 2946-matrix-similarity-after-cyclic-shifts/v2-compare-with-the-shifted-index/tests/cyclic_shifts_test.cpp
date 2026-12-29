#include "../src/cyclic_shifts.hpp"

#include "check.hpp"

static CyclicShifts solution;

TEST(examples) {
    expectFalse(solution.areSimilar({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, 4));
    expectTrue(solution.areSimilar({{1, 2, 1, 2}, {5, 5, 5, 5}, {6, 3, 6, 3}}, 2));
    expectTrue(solution.areSimilar({{2, 2}, {2, 2}}, 3));
    expectTrue(solution.areSimilar({{1, 2, 3}}, 3));
}
