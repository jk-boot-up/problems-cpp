#include "../src/possible_bipartition.hpp"

#include "check.hpp"

static PossibleBipartition solution;

TEST(examples) {
    expectTrue(solution.possibleBipartition(4, {{1, 2}, {1, 3}, {2, 4}}));
    expectFalse(solution.possibleBipartition(3, {{1, 2}, {1, 3}, {2, 3}}));
    expectFalse(solution.possibleBipartition(5, {{1, 2}, {2, 3}, {3, 4}, {4, 5}, {1, 5}}));
    expectTrue(solution.possibleBipartition(1, {}));
    expectTrue(solution.possibleBipartition(6, {{1, 2}, {3, 4}, {5, 6}, {1, 4}, {3, 6}}));
}
