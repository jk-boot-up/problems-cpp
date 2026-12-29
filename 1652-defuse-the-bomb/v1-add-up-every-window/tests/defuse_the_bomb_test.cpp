#include "../src/defuse_the_bomb.hpp"

#include "check.hpp"

static DefuseTheBomb solution;

TEST(examples) {
    expectEqual({12, 10, 16, 13}, solution.decrypt({5, 7, 1, 4}, 3));
    expectEqual({0, 0, 0, 0}, solution.decrypt({1, 2, 3, 4}, 0));
    expectEqual({12, 5, 6, 13}, solution.decrypt({2, 4, 9, 3}, -2));
    expectEqual({0}, solution.decrypt({7}, 0));
}
