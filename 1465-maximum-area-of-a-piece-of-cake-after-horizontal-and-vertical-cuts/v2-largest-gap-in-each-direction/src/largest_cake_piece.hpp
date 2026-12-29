#pragma once

#include <algorithm>
#include <vector>

class LargestCakePiece {
public:
    int maxArea(int h, int w, const std::vector<int>& horizontalCuts, const std::vector<int>& verticalCuts) {
        return static_cast<int>(static_cast<long long>(widest(h, horizontalCuts)) * widest(w, verticalCuts) %
                                1'000'000'007);
    }

private:
    int widest(int size, const std::vector<int>& cuts) {
        std::vector<int> sorted = cuts;
        std::sort(sorted.begin(), sorted.end());
        int best = size - sorted.back(), before = 0;
        for (int cut : sorted) {
            best = std::max(best, cut - before);
            before = cut;
        }
        return best;
    }
};
