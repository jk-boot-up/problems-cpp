#pragma once

#include <iterator>
#include <string>
#include <vector>

class TicTacToeWinner {
public:
    std::string tictactoe(const std::vector<std::vector<int>>& moves) {
        std::string board = "         ";
        for (int i = 0; i < std::ssize(moves); ++i) board[3 * moves[i][0] + moves[i][1]] = i % 2 == 0 ? 'A' : 'B';
        std::vector<std::vector<int>> lines = {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {0, 3, 6},
                                               {1, 4, 7}, {2, 5, 8}, {0, 4, 8}, {2, 4, 6}};
        for (const std::vector<int>& l : lines)
            if (board[l[0]] != ' ' && board[l[0]] == board[l[1]] && board[l[1]] == board[l[2]])
                return std::string(1, board[l[0]]);
        return std::ssize(moves) == 9 ? std::string("Draw") : "Pending";
    }
};
