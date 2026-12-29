#pragma once

#include <iterator>
#include <string>
#include <vector>

class SurroundedRegions {
public:
    void solve(std::vector<std::string>& board) {
        int m = std::ssize(board), n = std::ssize(board[0]);
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if (board[r][c] == 'O' && !seen[r][c]) check(board, seen, r, c);
    }

private:
    void check(std::vector<std::string>& board, std::vector<std::vector<bool>>& seen, int startRow, int startColumn) {
        int m = std::ssize(board), n = std::ssize(board[0]);
        std::vector<std::vector<int>> region{{startRow, startColumn}};
        seen[startRow][startColumn] = true;
        bool border = false;
        for (int i = 0; i < std::ssize(region); ++i) {
            int r = region[i][0], c = region[i][1];
            if (r == 0 || c == 0 || r == m - 1 || c == n - 1) border = true;
            for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int a = r + d[0], b = c + d[1];
                if (a < 0 || b < 0 || a == m || b == n || board[a][b] != 'O' || seen[a][b]) continue;
                seen[a][b] = true;
                region.push_back({a, b});
            }
        }
        if (!border)
            for (const std::vector<int>& cell : region) board[cell[0]][cell[1]] = 'X';
    }
};
