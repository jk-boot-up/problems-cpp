#pragma once

#include <string>
#include <vector>

class ValidSudoku {
public:
    bool isValidSudoku(const std::vector<std::string>& board) {
        std::vector<std::vector<bool>> rows(9, std::vector<bool>(9));
        std::vector<std::vector<bool>> cols(9, std::vector<bool>(9));
        std::vector<std::vector<bool>> boxes(9, std::vector<bool>(9));
        for (int r = 0; r < 9; ++r) {
            for (int c = 0; c < 9; ++c) {
                char ch = board[r][c];
                if (ch == '.') continue;
                int d = ch - '1', b = (r / 3) * 3 + c / 3;
                if (rows[r][d] || cols[c][d] || boxes[b][d]) return false;
                rows[r][d] = cols[c][d] = boxes[b][d] = true;
            }
        }
        return true;
    }
};
