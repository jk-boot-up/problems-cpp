#include "../src/search_rotated_array_ii.hpp"

#include "check.hpp"

static SearchRotatedArrayII solution;

TEST(examples) {
    expectTrue(solution.search({2, 5, 6, 0, 0, 1, 2}, 0));
    expectFalse(solution.search({2, 5, 6, 0, 0, 1, 2}, 3));
    expectTrue(solution.search({1, 0, 1, 1, 1}, 0));
}
