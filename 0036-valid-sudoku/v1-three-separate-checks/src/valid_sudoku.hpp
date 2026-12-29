#pragma once

#include <string>
#include <vector>

class ValidSudoku {
public:
    bool isValidSudoku(const std::vector<std::string>& board) {
        for (int i = 0; i < 9; ++i) {
            std::string column(9, '\0');
            std::string box(9, '\0');
            for (int k = 0; k < 9; ++k) {
                column[k] = board[k][i];
                box[k] = board[i / 3 * 3 + k / 3][i % 3 * 3 + k % 3];
            }
            if (repeats(board[i]) || repeats(column) || repeats(box)) return false;
        }
        return true;
    }

private:
    bool repeats(const std::string& group) {
        std::vector<bool> seen(10);
        for (char c : group) {
            if (c == '.') continue;
            if (seen[c - '0']) return true;
            seen[c - '0'] = true;
        }
        return false;
    }
};
