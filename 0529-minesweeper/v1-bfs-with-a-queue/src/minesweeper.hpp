#pragma once

#include <algorithm>
#include <queue>
#include <string>
#include <utility>
#include <vector>

class Minesweeper {
public:
    std::vector<std::string> updateBoard(std::vector<std::string>& board, const std::vector<int>& click) {
        if (board[click[0]][click[1]] == 'M') {
            board[click[0]][click[1]] = 'X';
            return board;
        }
        std::queue<std::vector<int>> queue;
        queue.push(click);
        board[click[0]][click[1]] = 'B';
        while (!queue.empty()) {
            std::vector<int> q = std::move(queue.front());
            queue.pop();
            int mines = 0;
            std::vector<std::vector<int>> hidden;
            for (int r = std::max(0, q[0] - 1); r <= std::min(q[0] + 1, static_cast<int>(board.size()) - 1); ++r) {
                for (int c = std::max(0, q[1] - 1); c <= std::min(q[1] + 1, static_cast<int>(board[0].size()) - 1);
                     ++c) {
                    if (board[r][c] == 'M') ++mines;
                    if (board[r][c] == 'E') hidden.push_back({r, c});
                }
            }
            if (mines > 0) board[q[0]][q[1]] = static_cast<char>('0' + mines);
            else
                for (const std::vector<int>& h : hidden) {
                    board[h[0]][h[1]] = 'B';
                    queue.push(h);
                }
        }
        return board;
    }
};
