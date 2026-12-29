#include "../src/v_shaped_diagonal.hpp"

#include "check.hpp"

static VShapedDiagonal solution;

TEST(examples) {
    expectEqual(5, solution.lenOfVDiagonal(
                       {{2, 2, 1, 2, 2}, {2, 0, 2, 2, 0}, {2, 0, 1, 1, 0}, {1, 0, 2, 2, 2}, {2, 0, 0, 2, 2}}));
    expectEqual(4, solution.lenOfVDiagonal(
                       {{2, 2, 2, 2, 2}, {2, 0, 2, 2, 0}, {2, 0, 1, 1, 0}, {1, 0, 2, 2, 2}, {2, 0, 0, 2, 2}}));
    expectEqual(5, solution.lenOfVDiagonal(
                       {{1, 2, 2, 2, 2}, {2, 2, 2, 2, 0}, {2, 0, 0, 0, 0}, {0, 0, 2, 2, 2}, {2, 0, 0, 2, 0}}));
    expectEqual(1, solution.lenOfVDiagonal({{1}}));
    expectEqual(0, solution.lenOfVDiagonal({{2, 0}}));
}
