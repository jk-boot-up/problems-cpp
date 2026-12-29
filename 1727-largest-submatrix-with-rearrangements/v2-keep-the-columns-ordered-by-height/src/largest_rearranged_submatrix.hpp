#pragma once

#include <algorithm>
#include <iterator>
#include <utility>
#include <vector>

class LargestRearrangedSubmatrix {
public:
    int largestSubmatrix(const std::vector<std::vector<int>>& matrix) {
        int best = 0;
        std::vector<std::vector<int>> columns;  // column and height, highest first
        for (const std::vector<int>& row : matrix) {
            std::vector<std::vector<int>> next;
            std::vector<bool> kept(row.size());
            for (const std::vector<int>& c : columns) {
                if (row[c[0]] == 0) continue;
                next.push_back({c[0], c[1] + 1});
                kept[c[0]] = true;
            }
            for (int c = 0; c < std::ssize(row); ++c)
                if (row[c] == 1 && !kept[c]) next.push_back({c, 1});
            for (int i = 0; i < std::ssize(next); ++i) best = std::max(best, (i + 1) * next[i][1]);
            columns = std::move(next);
        }
        return best;
    }
};
