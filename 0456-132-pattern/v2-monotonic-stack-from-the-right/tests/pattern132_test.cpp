#include "../src/pattern132.hpp"

#include <climits>

#include "check.hpp"

static Pattern132 solution;

TEST(examples) {
    expectFalse(solution.find132pattern({1, 2, 3, 4}));
    expectTrue(solution.find132pattern({3, 1, 4, 2}));
    expectTrue(solution.find132pattern({-1, 3, 2, 0}));
    expectFalse(solution.find132pattern({1, 0, 1, -4, -3}));
    expectTrue(solution.find132pattern({3, 5, 0, 3, 4}));
    expectFalse(solution.find132pattern({1}));
    expectFalse(solution.find132pattern({INT_MIN, INT_MIN}));
}
