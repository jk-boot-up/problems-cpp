#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxPointsOnALine {
public:
    int maxPoints(const std::vector<std::vector<int>>& points) {
        int n = std::ssize(points), best = std::min(n, 2);
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                long long dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int count = 2;
                for (int k = j + 1; k < n; ++k)
                    if (dx * (points[k][1] - points[i][1]) == dy * (points[k][0] - points[i][0])) ++count;
                best = std::max(best, count);
            }
        }
        return best;
    }
};
