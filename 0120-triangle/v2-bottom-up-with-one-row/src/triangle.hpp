#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class Triangle {
public:
    int minimumTotal(const std::vector<std::vector<int>>& triangle) {
        int n = std::ssize(triangle);
        std::vector<int> best(n + 1);
        for (int i = n - 1; i >= 0; --i) {
            const std::vector<int>& row = triangle[i];
            for (int j = 0; j <= i; ++j) {
                best[j] = row[j] + std::min(best[j], best[j + 1]);
            }
        }
        return best[0];
    }
};
