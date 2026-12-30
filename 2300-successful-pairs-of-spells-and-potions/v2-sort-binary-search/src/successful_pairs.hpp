#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class SuccessfulPairs {
public:
    std::vector<int> successfulPairs(const std::vector<int>& spells, const std::vector<int>& potions,
                                     long long success) {
        std::vector<int> p = potions;
        std::sort(p.begin(), p.end());
        std::vector<int> out(spells.size());
        for (int i = 0; i < std::ssize(spells); ++i) {
            long long need = (success + spells[i] - 1) / spells[i];
            int lo = 0, hi = std::ssize(p);
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (p[mid] < need) lo = mid + 1;
                else hi = mid;
            }
            out[i] = std::ssize(p) - lo;
        }
        return out;
    }
};
