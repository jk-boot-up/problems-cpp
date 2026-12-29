#include "../src/sum_of_distances.hpp"

#include "check.hpp"

static SumOfDistances solution;

TEST(examples) {
    expectEqual({8, 12, 6, 10, 10, 10}, solution.sumOfDistancesInTree(6, {{0, 1}, {0, 2}, {2, 3}, {2, 4}, {2, 5}}));
    expectEqual({0}, solution.sumOfDistancesInTree(1, {}));
    expectEqual({1, 1}, solution.sumOfDistancesInTree(2, {{1, 0}}));
    expectEqual({4, 4, 6, 6}, solution.sumOfDistancesInTree(4, {{0, 1}, {1, 2}, {0, 3}}));
}
