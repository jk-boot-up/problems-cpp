#include "../src/zero_one_matrix.hpp"

#include "check.hpp"

static ZeroOneMatrix solution;

TEST(examples) {
    expectEqual({{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}, solution.updateMatrix({{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}));
    expectEqual({{0, 0, 0}, {0, 1, 0}, {1, 2, 1}}, solution.updateMatrix({{0, 0, 0}, {0, 1, 0}, {1, 1, 1}}));
    expectEqual({{4, 3, 2, 1, 0}}, solution.updateMatrix({{1, 1, 1, 1, 0}}));
    expectEqual({{2, 1, 2}, {1, 0, 1}, {2, 1, 2}}, solution.updateMatrix({{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}));
}
