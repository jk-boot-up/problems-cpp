#include "../src/champagne_tower.hpp"

#include "check.hpp"

static ChampagneTower solution;

TEST(examples) {
    expectNear(0.0, solution.champagneTower(1, 1, 1), 1e-5);
    expectNear(0.5, solution.champagneTower(2, 1, 1), 1e-5);
    expectNear(1.0, solution.champagneTower(100000009, 33, 17), 1e-5);
    expectNear(0.25, solution.champagneTower(4, 2, 0), 1e-5);
}
