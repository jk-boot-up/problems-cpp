#include "../src/snakes_and_ladders.hpp"

#include <vector>

#include "check.hpp"

static SnakesAndLadders solution;

TEST(example) {
    std::vector<std::vector<int>> board = {{-1, -1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1, -1},
                                           {-1, -1, -1, -1, -1, -1}, {-1, 35, -1, -1, 13, -1},
                                           {-1, -1, -1, -1, -1, -1}, {-1, 15, -1, -1, -1, -1}};
    expectEqual(4, solution.snakesAndLadders(board));
}

TEST(small) { expectEqual(1, solution.snakesAndLadders({{-1, -1}, {-1, 3}})); }

TEST(plainBoard) { expectEqual(2, solution.snakesAndLadders({{-1, -1, -1}, {-1, -1, -1}, {-1, -1, -1}})); }
