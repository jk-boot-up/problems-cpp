#pragma once

#include <algorithm>
#include <vector>

class ChampagneTower {
public:
    double champagneTower(int poured, int query_row, int query_glass) {
        std::vector<double> row(query_row + 2);
        row[0] = poured;
        for (int r = 0; r < query_row; ++r) {
            for (int g = r; g >= 0; --g) {
                double half = std::max<double>(0, (row[g] - 1) / 2);
                row[g + 1] += half;
                row[g] = half;
            }
        }
        return std::min<double>(1, row[query_glass]);
    }
};
