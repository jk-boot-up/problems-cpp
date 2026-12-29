#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class Minesweeper {
public:
    std::vector<std::string> updateBoard(std::vector<std::string>& board, const std::vector<int>& click) {
        int r = click[0], c = click[1];
        if (board[r][c] == 'M') board[r][c] = 'X';
        else reveal(board, r, c);
        return board;
    }

private:
    void reveal(std::vector<std::string>& b, int r, int c) {
        if (r < 0 || c < 0 || r == std::ssize(b) || c == std::ssize(b[0]) || b[r][c] != 'E') return;
        int mines = 0;
        for (int i = std::max(0, r - 1); i <= std::min(r + 1, static_cast<int>(b.size()) - 1); ++i)
            for (int j = std::max(0, c - 1); j <= std::min(c + 1, static_cast<int>(b[0].size()) - 1); ++j)
                if (b[i][j] == 'M') ++mines;
        if (mines > 0) {
            b[r][c] = static_cast<char>('0' + mines);
            return;
        }
        b[r][c] = 'B';
        for (int i = r - 1; i <= r + 1; ++i)
            for (int j = c - 1; j <= c + 1; ++j) reveal(b, i, j);
    }
};
