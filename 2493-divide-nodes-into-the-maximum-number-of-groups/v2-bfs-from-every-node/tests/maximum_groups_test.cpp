#include "../src/maximum_groups.hpp"

#include "check.hpp"

static MaximumGroups solution;

TEST(examples) {
    expectEqual(4, solution.magnificentSets(6, {{1, 2}, {1, 4}, {1, 5}, {2, 6}, {2, 3}, {4, 6}}));
    expectEqual(-1, solution.magnificentSets(3, {{1, 2}, {2, 3}, {3, 1}}));
    expectEqual(5, solution.magnificentSets(5, {{1, 2}, {3, 4}}));
    expectEqual(3, solution.magnificentSets(4, {{1, 2}, {2, 3}, {3, 4}, {4, 1}}));
}
