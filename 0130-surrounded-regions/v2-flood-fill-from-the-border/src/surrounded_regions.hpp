#pragma once

#include <iterator>
#include <stack>
#include <string>
#include <utility>
#include <vector>

class SurroundedRegions {
public:
    void solve(std::vector<std::string>& board) {
        int m = std::ssize(board), n = std::ssize(board[0]);
        std::stack<std::vector<int>> stack;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if ((r == 0 || c == 0 || r == m - 1 || c == n - 1) && board[r][c] == 'O') {
                    board[r][c] = '#';
                    stack.push({r, c});
                }
            }
        }
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!stack.empty()) {
            std::vector<int> cell = std::move(stack.top());
            stack.pop();
            for (const std::vector<int>& d : dirs) {
                int nr = cell[0] + d[0], nc = cell[1] + d[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && board[nr][nc] == 'O') {
                    board[nr][nc] = '#';
                    stack.push({nr, nc});
                }
            }
        }
        for (std::string& row : board) {
            for (int c = 0; c < n; ++c) {
                row[c] = row[c] == '#' ? 'O' : 'X';
            }
        }
    }
};
