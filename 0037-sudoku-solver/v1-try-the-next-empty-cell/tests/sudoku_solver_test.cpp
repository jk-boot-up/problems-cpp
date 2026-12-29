#include "../src/sudoku_solver.hpp"

#include <string>
#include <vector>

#include "check.hpp"

TEST(classic) {
    std::vector<std::string> in = {"53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
                                   "7...2...6", ".6....28.", "...419..5", "....8..79"};
    std::vector<std::string> out = {"534678912", "672195348", "198342567", "859761423", "426853791",
                                    "713924856", "961537284", "287419635", "345286179"};
    std::vector<std::string> board = in;
    SudokuSolver().solveSudoku(board);
    for (int i = 0; i < 9; ++i) expectEqual(out[i], board[i]);
}
