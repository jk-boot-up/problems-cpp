#include "../src/as_far_from_land.hpp"

#include "check.hpp"

static AsFarFromLand solution;

TEST(examples) {
    expectEqual(2, solution.maxDistance({{1, 0, 1}, {0, 0, 0}, {1, 0, 1}}));
    expectEqual(4, solution.maxDistance({{1, 0, 0}, {0, 0, 0}, {0, 0, 0}}));
    expectEqual(-1, solution.maxDistance({{1, 1}, {1, 1}}));
    expectEqual(-1, solution.maxDistance({{0, 0}, {0, 0}}));
}
