#include "../src/brick_wall.hpp"

#include "check.hpp"

static BrickWall solution;

TEST(examples) {
    expectEqual(2, solution.leastBricks({{1, 2, 2, 1}, {3, 1, 2}, {1, 3, 2}, {2, 4}, {3, 1, 2}, {1, 3, 1, 1}}));
    expectEqual(3, solution.leastBricks({{1}, {1}, {1}}));
    expectEqual(0, solution.leastBricks({{1, 1}, {1, 1}}));
}
