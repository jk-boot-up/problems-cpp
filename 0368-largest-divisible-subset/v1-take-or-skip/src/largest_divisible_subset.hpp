#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LargestDivisibleSubset {
    std::vector<int> best;

public:
    std::vector<int> largestDivisibleSubset(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        best = {};
        std::vector<int> chain;
        choose(nums, 0, chain);
        return best;
    }

private:
    void choose(const std::vector<int>& nums, int i, std::vector<int>& chain) {
        if (std::ssize(chain) > std::ssize(best)) best = chain;
        if (i == std::ssize(nums) || std::ssize(chain) + std::ssize(nums) - i <= std::ssize(best)) return;
        if (chain.empty() || nums[i] % chain.back() == 0) {
            chain.push_back(nums[i]);
            choose(nums, i + 1, chain);
            chain.pop_back();
        }
        choose(nums, i + 1, chain);
    }
};
