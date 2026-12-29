#pragma once

#include <algorithm>
#include <utility>
#include <vector>

class CombinationSum {
public:
    std::vector<std::vector<int>> combinationSum(const std::vector<int>& candidates, int target) {
        std::vector<int> sorted = candidates;
        std::sort(sorted.begin(), sorted.end());
        std::vector<std::vector<std::vector<int>>> ways(target + 1);
        ways[0].emplace_back();
        for (int candidate : sorted) {
            for (int s = candidate; s <= target; ++s) {
                for (const std::vector<int>& smaller : ways[s - candidate]) {
                    std::vector<int> longer = smaller;
                    longer.push_back(candidate);
                    ways[s].push_back(std::move(longer));
                }
            }
        }
        return ways[target];
    }
};
