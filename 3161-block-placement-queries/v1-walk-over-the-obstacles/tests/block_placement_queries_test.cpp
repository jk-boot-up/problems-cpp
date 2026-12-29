#include "../src/block_placement_queries.hpp"

#include "check.hpp"

static BlockPlacementQueries solution;

TEST(examples) {
    expectEqual({false, true, true}, solution.getResults({{1, 2}, {2, 3, 3}, {2, 3, 1}, {2, 2, 2}}));
    expectEqual({true, true, false}, solution.getResults({{1, 7}, {2, 7, 6}, {1, 2}, {2, 7, 5}, {2, 7, 6}}));
    expectEqual({true, false}, solution.getResults({{2, 4, 4}, {2, 4, 5}}));
}
