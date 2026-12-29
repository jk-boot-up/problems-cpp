#pragma once

#include <iterator>
#include <string>
#include <vector>

class BattleshipsInBoard {
public:
    int countBattleships(const std::vector<std::string>& board) {
        std::vector<std::vector<bool>> seen(board.size(), std::vector<bool>(board[0].size()));
        int ships = 0;
        for (int r = 0; r < std::ssize(board); ++r)
            for (int c = 0; c < std::ssize(board[0]); ++c)
                if (mark(board, seen, r, c)) ++ships;
        return ships;
    }

private:
    bool mark(const std::vector<std::string>& board, std::vector<std::vector<bool>>& seen, int r, int c) {
        if (r < 0 || c < 0 || r == std::ssize(board) || c == std::ssize(board[0]) || seen[r][c] || board[r][c] == '.')
            return false;
        seen[r][c] = true;
        mark(board, seen, r + 1, c);
        mark(board, seen, r - 1, c);
        mark(board, seen, r, c + 1);
        mark(board, seen, r, c - 1);
        return true;
    }
};
