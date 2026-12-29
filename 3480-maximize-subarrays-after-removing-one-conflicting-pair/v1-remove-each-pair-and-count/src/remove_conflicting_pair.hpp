#pragma once

#include <algorithm>
#include <vector>

class RemoveConflictingPair {
public:
    long long maxSubarrays(int n, const std::vector<std::vector<int>>& conflictingPairs) {
        long long best = 0;
        for (const std::vector<int>& removed : conflictingPairs) {
            std::vector<int> limit(n + 1);
            for (const std::vector<int>& p : conflictingPairs) {
                if (p == removed) continue;
                int b = std::max(p[0], p[1]);
                limit[b] = std::max(limit[b], std::min(p[0], p[1]));
            }
            long long count = 0;
            for (int r = 1; r <= n; ++r) {
                limit[r] = std::max(limit[r], limit[r - 1]);
                count += r - limit[r];
            }
            best = std::max(best, count);
        }
        return best;
    }
};
