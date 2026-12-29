#include "../src/path_with_maximum_gold.hpp"

#include <vector>

#include "check.hpp"

static PathWithMaximumGold solution;

TEST(examples) {
    expectEqual(24, solution.getMaximumGold(lvalue(std::vector<std::vector<int>>{{0, 6, 0}, {5, 8, 7}, {0, 9, 0}})));
    expectEqual(28, solution.getMaximumGold(
                        lvalue(std::vector<std::vector<int>>{{1, 0, 7}, {2, 0, 6}, {3, 4, 5}, {0, 3, 0}, {9, 0, 20}})));
    expectEqual(0, solution.getMaximumGold(lvalue(std::vector<std::vector<int>>{{0}})));
}

TEST(gridIsRestored) {
    std::vector<std::vector<int>> g = {{0, 6, 0}, {5, 8, 7}, {0, 9, 0}};
    solution.getMaximumGold(g);
    expectEqual({{0, 6, 0}, {5, 8, 7}, {0, 9, 0}}, g);
}
