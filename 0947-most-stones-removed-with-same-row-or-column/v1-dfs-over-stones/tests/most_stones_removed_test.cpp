#include "../src/most_stones_removed.hpp"

#include "check.hpp"

static MostStonesRemoved solution;

TEST(examples) {
    expectEqual(5, solution.removeStones({{0, 0}, {0, 1}, {1, 0}, {1, 2}, {2, 1}, {2, 2}}));
    expectEqual(3, solution.removeStones({{0, 0}, {0, 2}, {1, 1}, {2, 0}, {2, 2}}));
    expectEqual(0, solution.removeStones({{0, 0}}));
    expectEqual(1, solution.removeStones({{5000, 1}, {5000, 9999}}));
}
