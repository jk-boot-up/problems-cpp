#include "../src/tic_tac_toe_winner.hpp"

#include "check.hpp"

static TicTacToeWinner solution;

TEST(examples) {
    expectEqual("A", solution.tictactoe({{0, 0}, {2, 0}, {1, 1}, {2, 1}, {2, 2}}));
    expectEqual("B", solution.tictactoe({{0, 0}, {1, 1}, {0, 1}, {0, 2}, {1, 0}, {2, 0}}));
    expectEqual("Draw", solution.tictactoe({{0, 0}, {1, 1}, {2, 0}, {1, 0}, {1, 2}, {2, 1}, {0, 1}, {0, 2}, {2, 2}}));
    expectEqual("Pending", solution.tictactoe({{0, 0}, {1, 1}}));
}
