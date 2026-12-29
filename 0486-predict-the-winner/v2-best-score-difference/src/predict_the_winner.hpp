#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class PredictTheWinner {
public:
    bool predictTheWinner(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> lead(n);
        for (int i = n - 1; i >= 0; --i) {
            lead[i] = nums[i];
            for (int j = i + 1; j < n; ++j) lead[j] = std::max(nums[i] - lead[j], nums[j] - lead[j - 1]);
        }
        return lead[n - 1] >= 0;
    }
};
