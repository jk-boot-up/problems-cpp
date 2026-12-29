#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class StoneGame {
public:
    bool stoneGame(const std::vector<int>& piles) {
        int n = std::ssize(piles);
        std::vector<std::vector<int>> lead(n, std::vector<int>(n));
        for (int i = n - 1; i >= 0; --i) {
            lead[i][i] = piles[i];
            for (int j = i + 1; j < n; ++j) lead[i][j] = std::max(piles[i] - lead[i + 1][j], piles[j] - lead[i][j - 1]);
        }
        return lead[0][n - 1] > 0;
    }
};
