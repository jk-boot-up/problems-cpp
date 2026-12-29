#include "../src/game_of_life.hpp"

#include <vector>

#include "check.hpp"

static GameOfLife solution;

TEST(glider) {
    std::vector<std::vector<int>> b = {{0, 1, 0}, {0, 0, 1}, {1, 1, 1}, {0, 0, 0}};
    solution.gameOfLife(b);
    expectEqual({{0, 0, 0}, {1, 0, 1}, {0, 1, 1}, {0, 1, 0}}, b);
}

TEST(block) {
    std::vector<std::vector<int>> b = {{1, 1}, {1, 0}};
    solution.gameOfLife(b);
    expectEqual({{1, 1}, {1, 1}}, b);
}

TEST(blinker) {
    std::vector<std::vector<int>> b = {{0, 0, 0}, {1, 1, 1}, {0, 0, 0}};
    solution.gameOfLife(b);
    expectEqual({{0, 1, 0}, {0, 1, 0}, {0, 1, 0}}, b);
}
