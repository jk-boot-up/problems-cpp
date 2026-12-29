#include "../src/spreading_fire.hpp"

#include "check.hpp"

static SpreadingFire solution;

TEST(examples) {
    expectEqual(3, solution.maximumMinutes({{0, 2, 0, 0, 0, 0, 0},
                                            {0, 0, 0, 2, 2, 1, 0},
                                            {0, 2, 0, 0, 1, 2, 0},
                                            {0, 0, 2, 2, 2, 0, 2},
                                            {0, 0, 0, 0, 0, 0, 0}}));
    expectEqual(-1, solution.maximumMinutes({{0, 0, 0, 0}, {0, 1, 2, 0}, {0, 2, 0, 0}}));
    expectEqual(1000000000, solution.maximumMinutes({{0, 0, 0}, {2, 2, 0}, {1, 2, 0}}));
}
