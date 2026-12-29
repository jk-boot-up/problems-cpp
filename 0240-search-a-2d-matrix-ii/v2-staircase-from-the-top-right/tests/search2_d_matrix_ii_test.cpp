#include "../src/search2_d_matrix_ii.hpp"

#include <vector>

#include "check.hpp"

static Search2DMatrixII solution;
static std::vector<std::vector<int>> m = {
    {1, 4, 7, 11, 15}, {2, 5, 8, 12, 19}, {3, 6, 9, 16, 22}, {10, 13, 14, 17, 24}, {18, 21, 23, 26, 30}};

static void searches(int target, bool expected) { expectEqual(expected, solution.searchMatrix(m, target)); }

TEST(searchesTable) {
    searches(5, true);
    searches(20, false);
    searches(30, true);
    searches(1, true);
    searches(0, false);
}
