#include "../src/flower_game.hpp"

#include "check.hpp"

static FlowerGame solution;

TEST(examples) {
    expectEqual(3LL, solution.flowerGame(3, 2));
    expectEqual(0LL, solution.flowerGame(1, 1));
    expectEqual(7LL, solution.flowerGame(3, 5));
    expectEqual(50000000LL, solution.flowerGame(10000, 10000));
}
