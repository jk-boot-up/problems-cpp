#include "../src/transpose_matrix.hpp"

#include "check.hpp"

static TransposeMatrix solution;

TEST(examples) {
    expectEqual({{1, 4, 7}, {2, 5, 8}, {3, 6, 9}}, solution.transpose({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
    expectEqual({{1, 4}, {2, 5}, {3, 6}}, solution.transpose({{1, 2, 3}, {4, 5, 6}}));
    expectEqual({{7}}, solution.transpose({{7}}));
}
