#include "../src/is_graph_bipartite.hpp"

#include "check.hpp"

static IsGraphBipartite solution;

TEST(examples) {
    expectFalse(solution.isBipartite({{1, 2, 3}, {0, 2}, {0, 1, 3}, {0, 2}}));
    expectTrue(solution.isBipartite({{1, 3}, {0, 2}, {1, 3}, {0, 2}}));
    expectTrue(solution.isBipartite({{}, {2}, {1}}));
}
