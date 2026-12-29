#pragma once

#include <algorithm>
#include <vector>

class ChampagneTower {
    std::vector<std::vector<double>> memo;
    int poured = 0;

public:
    double champagneTower(int poured, int query_row, int query_glass) {
        this->poured = poured;
        memo.assign(query_row + 1, std::vector<double>(query_row + 1, -1));
        return std::min<double>(1, amount(query_row, query_glass));
    }

private:
    double amount(int row, int glass) {
        if (glass < 0 || glass > row) return 0;
        if (row == 0) return poured;
        if (memo[row][glass] < 0) {
            double left = std::max<double>(0, amount(row - 1, glass - 1) - 1),
                   right = std::max<double>(0, amount(row - 1, glass) - 1);
            memo[row][glass] = (left + right) / 2;
        }
        return memo[row][glass];
    }
};
