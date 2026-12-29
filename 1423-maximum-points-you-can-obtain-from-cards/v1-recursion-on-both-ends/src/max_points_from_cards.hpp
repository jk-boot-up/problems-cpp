#pragma once

#include <algorithm>
#include <vector>

class MaxPointsFromCards {
public:
    int maxScore(const std::vector<int>& cardPoints, int k) {
        return take(cardPoints, 0, static_cast<int>(cardPoints.size()) - 1, k);
    }

private:
    int take(const std::vector<int>& c, int l, int r, int k) {
        if (k == 0) return 0;
        return std::max(c[l] + take(c, l + 1, r, k - 1), c[r] + take(c, l, r - 1, k - 1));
    }
};
