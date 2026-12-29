#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RemoveBoxes {
    std::vector<int> boxes;
    std::vector<std::vector<std::vector<int>>> memo;

public:
    int removeBoxes(const std::vector<int>& boxes) {
        int n = std::ssize(boxes);
        this->boxes = boxes;
        memo = std::vector<std::vector<std::vector<int>>>(n, std::vector<std::vector<int>>(n, std::vector<int>(n)));
        return best(0, n - 1, 0);
    }

private:
    int best(int l, int r, int k) {
        if (l > r) return 0;
        if (memo[l][r][k] > 0) return memo[l][r][k];
        int start = l, group = k;
        while (l < r && boxes[l + 1] == boxes[l]) {
            // equal neighbours always go together
            ++l;
            ++k;
        }
        int points = (k + 1) * (k + 1) + best(l + 1, r, 0);
        for (int m = l + 1; m <= r; ++m)
            if (boxes[m] == boxes[l]) points = std::max(points, best(l + 1, m - 1, 0) + best(m, r, k + 1));
        return memo[start][r][group] = points;
    }
};
