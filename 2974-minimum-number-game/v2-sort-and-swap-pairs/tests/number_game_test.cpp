#include "../src/number_game.hpp"

#include "check.hpp"

static NumberGame solution;

TEST(examples) {
    expectEqual({3, 2, 5, 4}, solution.numberGame({5, 4, 2, 3}));
    expectEqual({5, 2}, solution.numberGame({2, 5}));
    expectEqual({1, 1, 2, 2}, solution.numberGame({2, 1, 2, 1}));
}
