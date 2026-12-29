#include "../src/search2_d_matrix.hpp"

#include <vector>

#include "check.hpp"

static Search2DMatrix solution;
static std::vector<std::vector<int>> matrix = {{1, 3, 5, 7}, {10, 11, 16, 20}, {23, 30, 34, 60}};

static void searches(int target, bool expected) { expectEqual(expected, solution.searchMatrix(matrix, target)); }

TEST(searchesTable) {
    searches(3, true);
    searches(13, false);
    searches(1, true);
    searches(60, true);
    searches(0, false);
    searches(61, false);
}
