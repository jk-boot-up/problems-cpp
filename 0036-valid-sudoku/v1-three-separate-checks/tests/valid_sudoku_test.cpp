#include "../src/valid_sudoku.hpp"

#include <string>
#include <vector>

#include "check.hpp"

static ValidSudoku solution;

static std::vector<std::string> board(const std::vector<std::string>& rows) { return rows; }

static const std::vector<std::string> VALID = {"53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
                                               "7...2...6", ".6....28.", "...419..5", "....8..79"};

TEST(validBoard) { expectTrue(solution.isValidSudoku(board(VALID))); }

TEST(duplicateInColumn) {
    std::vector<std::string> rows = VALID;
    rows[0] = "83..7....";
    expectFalse(solution.isValidSudoku(board(rows)));
}

TEST(duplicateInBox) {
    std::vector<std::string> rows = VALID;
    rows[1] = "6.5195...";
    expectFalse(solution.isValidSudoku(board(rows)));
}
