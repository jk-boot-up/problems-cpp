#pragma once

#include <cstdlib>
#include <iterator>
#include <string>
#include <vector>

class NQueens {
public:
    std::vector<std::vector<std::string>> solveNQueens(int n) {
        std::vector<std::vector<std::string>> out;
        std::vector<int> column(n);
        std::vector<bool> used(n);
        place(0, column, used, out);
        return out;
    }

private:
    void place(int row, std::vector<int>& column, std::vector<bool>& used, std::vector<std::vector<std::string>>& out) {
        int n = std::ssize(column);
        if (row == n) {
            if (peaceful(column)) out.push_back(board(column));
            return;
        }
        for (int c = 0; c < n; ++c) {
            if (used[c]) continue;
            used[c] = true;
            column[row] = c;
            place(row + 1, column, used, out);
            used[c] = false;
        }
    }

    bool peaceful(const std::vector<int>& column) {
        for (int a = 0; a < std::ssize(column); ++a)
            for (int b = a + 1; b < std::ssize(column); ++b)
                if (b - a == std::abs(column[a] - column[b])) return false;
        return true;
    }

    std::vector<std::string> board(const std::vector<int>& column) {
        std::vector<std::string> rows;
        for (int c : column) rows.push_back(std::string(c, '.') + "Q" + std::string(std::ssize(column) - c - 1, '.'));
        return rows;
    }
};
