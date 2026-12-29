#pragma once

#include <algorithm>
#include <vector>

class RemoveConflictingPair {
public:
    long long maxSubarrays(int n, const std::vector<std::vector<int>>& conflictingPairs) {
        std::vector<std::vector<int>> partners(n + 1);
        for (const std::vector<int>& p : conflictingPairs)
            partners[std::max(p[0], p[1])].push_back(std::min(p[0], p[1]));
        long long total = 0, bestGain = 0;
        std::vector<long long> gain(n + 1);
        int first = 0, second = 0;
        for (int r = 1; r <= n; ++r) {
            for (int a : partners[r]) {
                if (a > first) {
                    second = first;
                    first = a;
                } else second = std::max(second, a);
            }
            total += r - first;
            gain[first] += first - second;
            bestGain = std::max(bestGain, gain[first]);
        }
        return total + bestGain;
    }
};
