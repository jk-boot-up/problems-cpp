#pragma once

#include <iterator>
#include <string>
#include <vector>

class BattleshipsInBoard {
public:
    int countBattleships(const std::vector<std::string>& board) {
        int count = 0;
        for (int r = 0; r < std::ssize(board); ++r)
            for (int c = 0; c < std::ssize(board[0]); ++c) {
                if (board[r][c] != 'X') continue;
                if (r > 0 && board[r - 1][c] == 'X') continue;
                if (c > 0 && board[r][c - 1] == 'X') continue;
                ++count;
            }
        return count;
    }
};
