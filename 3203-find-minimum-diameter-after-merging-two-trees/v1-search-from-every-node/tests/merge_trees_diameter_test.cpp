#include "../src/merge_trees_diameter.hpp"

#include "check.hpp"

static MergeTreesDiameter solution;

TEST(examples) {
    expectEqual(3, solution.minimumDiameterAfterMerge({{0, 1}, {0, 2}, {0, 3}}, {{0, 1}}));
    expectEqual(5, solution.minimumDiameterAfterMerge({{0, 1}, {0, 2}, {0, 3}, {2, 4}, {2, 5}, {3, 6}, {2, 7}},
                                                      {{0, 1}, {0, 2}, {0, 3}, {2, 4}, {2, 5}, {3, 6}, {2, 7}}));
    expectEqual(1, solution.minimumDiameterAfterMerge({}, {}));
    expectEqual(5, solution.minimumDiameterAfterMerge({{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}}, {}));
}
