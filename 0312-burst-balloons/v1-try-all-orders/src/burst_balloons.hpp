#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BurstBalloons {
public:
    int maxCoins(const std::vector<int>& nums) {
        std::vector<int> row(nums.begin(), nums.end());
        return best(row);
    }

private:
    int best(const std::vector<int>& row) {
        int most = 0;
        for (int i = 0; i < std::ssize(row); ++i) {
            int coins = row[i] * (i > 0 ? row[i - 1] : 1) * (i + 1 < std::ssize(row) ? row[i + 1] : 1);
            std::vector<int> rest = row;
            rest.erase(rest.begin() + i);
            most = std::max(most, coins + best(rest));
        }
        return most;
    }
};
