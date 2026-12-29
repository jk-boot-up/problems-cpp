#include "../src/spiral_walk.hpp"

#include <iterator>

#include "check.hpp"

static SpiralWalk solution;

TEST(examples) {
    expectEqual({{0, 0}, {0, 1}, {0, 2}, {0, 3}}, solution.spiralMatrixIII(1, 4, 0, 0));
    expectEqual({{0, 0}}, solution.spiralMatrixIII(1, 1, 0, 0));
    expectEqual({{1, 1}, {1, 2}, {2, 2}, {2, 1}, {2, 0}, {1, 0}, {0, 0}, {0, 1}, {0, 2}},
                solution.spiralMatrixIII(3, 3, 1, 1));
    expectEqual(30, std::ssize(solution.spiralMatrixIII(5, 6, 1, 4)));
    expectEqual({0, 0}, solution.spiralMatrixIII(5, 6, 1, 4)[29]);
}
