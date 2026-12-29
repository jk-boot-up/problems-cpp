#pragma once

#include <algorithm>
#include <vector>

class MaximumGroups {
public:
    int magnificentSets(int n, const std::vector<std::vector<int>>& edges) {
        int far = 1'000'000, total = 0;
        std::vector<std::vector<int>> d(n, std::vector<int>(n));
        for (int i = 0; i < n; ++i) {
            std::fill(d[i].begin(), d[i].end(), far);
            d[i][i] = 0;
        }
        for (const std::vector<int>& e : edges) d[e[0] - 1][e[1] - 1] = d[e[1] - 1][e[0] - 1] = 1;
        for (int k = 0; k < n; ++k)
            for (int i = 0; i < n; ++i)
                for (int j = 0; j < n; ++j) d[i][j] = std::min(d[i][j], d[i][k] + d[k][j]);
        std::vector<bool> done(n);
        for (int i = 0; i < n; ++i) {
            for (const std::vector<int>& e : edges)
                if (d[i][e[0] - 1] < far && d[i][e[0] - 1] == d[i][e[1] - 1]) return -1;
            if (done[i]) continue;
            int longest = 0;
            for (int a = 0; a < n; ++a) {
                if (d[i][a] == far) continue;
                done[a] = true;
                for (int x : d[a])
                    if (x < far) longest = std::max(longest, x);
            }
            total += longest + 1;
        }
        return total;
    }
};
