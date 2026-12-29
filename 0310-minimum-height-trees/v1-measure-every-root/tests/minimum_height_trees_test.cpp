#include "../src/minimum_height_trees.hpp"

#include <algorithm>
#include <vector>

#include "check.hpp"

static MinimumHeightTrees solution;

static std::vector<int> solve(int n, const std::vector<std::vector<int>>& edges) {
    std::vector<int> out = solution.findMinHeightTrees(n, edges);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({1}, solve(4, {{1, 0}, {1, 2}, {1, 3}}));
    expectEqual({3, 4}, solve(6, {{3, 0}, {3, 1}, {3, 2}, {3, 4}, {5, 4}}));
    expectEqual({0}, solve(1, {}));
    expectEqual({0, 1}, solve(2, {{0, 1}}));
}
