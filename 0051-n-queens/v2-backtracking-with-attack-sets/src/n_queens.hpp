#pragma once

#include <string>
#include <utility>
#include <vector>

class NQueens {
public:
    std::vector<std::vector<std::string>> solveNQueens(int n) {
        std::vector<std::vector<std::string>> out;
        std::vector<int> queens(n);
        std::vector<bool> col(n);
        std::vector<bool> d1(2 * n);
        std::vector<bool> d2(2 * n);
        place(n, 0, queens, col, d1, d2, out);
        return out;
    }

private:
    void place(int n, int r, std::vector<int>& queens, std::vector<bool>& col, std::vector<bool>& d1,
               std::vector<bool>& d2, std::vector<std::vector<std::string>>& out) {
        if (r == n) {
            std::vector<std::string> board;
            for (int q : queens) {
                std::string row(n, '.');
                row[q] = 'Q';
                board.push_back(std::move(row));
            }
            out.push_back(board);
            return;
        }
        for (int c = 0; c < n; ++c) {
            if (col[c] || d1[r + c] || d2[r - c + n - 1]) continue;
            queens[r] = c;
            col[c] = d1[r + c] = d2[r - c + n - 1] = true;
            place(n, r + 1, queens, col, d1, d2, out);
            col[c] = d1[r + c] = d2[r - c + n - 1] = false;
        }
    }
};
