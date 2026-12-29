#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxPointsFromCards {
public:
    int maxScore(const std::vector<int>& cardPoints, int k) {
        int sum = 0;
        for (int i = 0; i < k; ++i) sum += cardPoints[i];
        int best = sum;
        for (int back = 1; back <= k; ++back) {
            sum += cardPoints[std::ssize(cardPoints) - back] - cardPoints[k - back];
            best = std::max(best, sum);
        }
        return best;
    }
};
