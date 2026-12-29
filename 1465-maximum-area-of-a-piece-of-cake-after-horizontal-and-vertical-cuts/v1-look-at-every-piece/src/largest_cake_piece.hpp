#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LargestCakePiece {
public:
    int maxArea(int h, int w, const std::vector<int>& horizontalCuts, const std::vector<int>& verticalCuts) {
        std::vector<int> rows = edges(h, horizontalCuts), cols = edges(w, verticalCuts);
        long long best = 0;
        for (int r = 1; r < std::ssize(rows); ++r) {
            for (int c = 1; c < std::ssize(cols); ++c) {
                best = std::max(best, static_cast<long long>(rows[r] - rows[r - 1]) * (cols[c] - cols[c - 1]));
            }
        }
        return static_cast<int>(best % 1'000'000'007);
    }

private:
    /** The cuts with both edges of the cake, sorted. */
    std::vector<int> edges(int size, std::vector<int> cuts) {
        cuts.push_back(0);
        cuts.push_back(size);
        std::sort(cuts.begin(), cuts.end());
        return cuts;
    }
};
