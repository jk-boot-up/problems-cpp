#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class CountShortestPaths {
public:
    int countPaths(int n, const std::vector<std::vector<int>>& roads) {
        long long far = LLONG_MAX / 4;
        std::vector<std::vector<long long>> time(n, std::vector<long long>(n));
        std::vector<std::vector<long long>> ways(n, std::vector<long long>(n));
        for (int i = 0; i < n; ++i) {
            std::fill(time[i].begin(), time[i].end(), far);
            time[i][i] = 0;
            ways[i][i] = 1;
        }
        for (const std::vector<int>& r : roads) {
            time[r[0]][r[1]] = time[r[1]][r[0]] = r[2];
            ways[r[0]][r[1]] = ways[r[1]][r[0]] = 1;
        }
        for (int k = 0; k < n; ++k) {
            for (int i = 0; i < n; ++i) {
                for (int j = 0; j < n; ++j) {
                    if (i == k || j == k || time[i][k] + time[k][j] >= far) continue;
                    long long t = time[i][k] + time[k][j], w = ways[i][k] * ways[k][j] % 1'000'000'007;
                    if (t < time[i][j]) {
                        time[i][j] = t;
                        ways[i][j] = w;
                    } else if (t == time[i][j]) ways[i][j] = (ways[i][j] + w) % 1'000'000'007;
                }
            }
        }
        return static_cast<int>(ways[0][n - 1]);
    }
};
