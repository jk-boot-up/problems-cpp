#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SnakesAndLadders {
public:
    int snakesAndLadders(const std::vector<std::vector<int>>& board) {
        int n = std::ssize(board), goal = n * n, unknown = goal + 1;
        std::vector<int> throwsTo(goal + 1, unknown);
        throwsTo[1] = 0;
        bool changed = true;
        while (changed) {
            changed = false;
            for (int square = 1; square < goal; ++square) {
                if (throwsTo[square] == unknown) continue;
                for (int next = square + 1; next <= std::min(square + 6, goal); ++next) {
                    int row = (next - 1) / n, column = (next - 1) % n;
                    int jump = board[n - 1 - row][row % 2 == 0 ? column : n - 1 - column];
                    int end = jump > 0 ? jump : next;
                    if (throwsTo[square] + 1 >= throwsTo[end]) continue;
                    throwsTo[end] = throwsTo[square] + 1;
                    changed = true;
                }
            }
        }
        return throwsTo[goal] == unknown ? -1 : throwsTo[goal];
    }
};
