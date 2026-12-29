#pragma once

#include <iterator>
#include <string>
#include <vector>

class SudokuSolver {
    std::vector<int> rows = std::vector<int>(9);
    std::vector<int> cols = std::vector<int>(9);
    std::vector<int> boxes = std::vector<int>(9);
    std::vector<std::vector<int>> empty;

public:
    void solveSudoku(std::vector<std::string>& board) {
        for (int r = 0; r < 9; ++r) {
            for (int c = 0; c < 9; ++c) {
                if (board[r][c] == '.') empty.push_back({r, c});
                else toggle(r, c, board[r][c] - '1');
            }
        }
        solve(board, 0);
    }

private:
    bool solve(std::vector<std::string>& board, int k) {
        if (k == std::ssize(empty)) return true;
        int r = empty[k][0], c = empty[k][1];
        int used = rows[r] | cols[c] | boxes[(r / 3) * 3 + c / 3];
        for (int d = 0; d < 9; ++d) {
            if (((used >> d) & 1) == 1) continue;
            toggle(r, c, d);
            board[r][c] = static_cast<char>('1' + d);
            if (solve(board, k + 1)) return true;
            toggle(r, c, d);
        }
        board[r][c] = '.';
        return false;
    }

    void toggle(int r, int c, int d) {
        rows[r] ^= 1 << d;
        cols[c] ^= 1 << d;
        boxes[(r / 3) * 3 + c / 3] ^= 1 << d;
    }
};
