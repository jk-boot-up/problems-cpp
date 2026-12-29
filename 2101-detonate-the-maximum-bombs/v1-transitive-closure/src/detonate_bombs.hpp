#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class DetonateBombs {
public:
    int maximumDetonation(const std::vector<std::vector<int>>& bombs) {
        int n = std::ssize(bombs), best = 0;
        std::vector<std::vector<bool>> reach(n, std::vector<bool>(n));
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                long long dx = bombs[i][0] - bombs[j][0], dy = bombs[i][1] - bombs[j][1], r = bombs[i][2];
                reach[i][j] = dx * dx + dy * dy <= r * r;
            }
        }
        for (int m = 0; m < n; ++m)
            for (int i = 0; i < n; ++i)
                for (int j = 0; j < n && reach[i][m]; ++j) reach[i][j] = reach[i][j] || reach[m][j];
        for (const std::vector<bool>& row : reach) {
            int count = 0;
            for (bool b : row)
                if (b) ++count;
            best = std::max(best, count);
        }
        return best;
    }
};
