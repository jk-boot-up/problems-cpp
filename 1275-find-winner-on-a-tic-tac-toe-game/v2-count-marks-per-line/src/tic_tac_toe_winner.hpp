#pragma once

#include <iterator>
#include <string>
#include <vector>

class TicTacToeWinner {
public:
    std::string tictactoe(const std::vector<std::vector<int>>& moves) {
        std::vector<int> rows(3);
        std::vector<int> cols(3);
        int down = 0, up = 0;
        for (int i = 0; i < std::ssize(moves); ++i) {
            int r = moves[i][0], c = moves[i][1], p = i % 2 == 0 ? 1 : -1;
            rows[r] += p;
            cols[c] += p;
            if (r == c) down += p;
            if (r + c == 2) up += p;
            if (rows[r] == 3 * p || cols[c] == 3 * p || down == 3 * p || up == 3 * p)
                return p == 1 ? std::string("A") : "B";
        }
        return std::ssize(moves) == 9 ? std::string("Draw") : "Pending";
    }
};
