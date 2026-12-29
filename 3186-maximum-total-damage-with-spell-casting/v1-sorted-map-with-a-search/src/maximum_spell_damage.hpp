#pragma once

#include <algorithm>
#include <iterator>
#include <map>
#include <vector>

class MaximumSpellDamage {
public:
    long long maximumTotalDamage(const std::vector<int>& power) {
        std::map<int, long long> sum, best;
        for (int p : power) sum[p] += p;
        long long result = 0;
        for (const auto& [damage, total] : sum) {
            auto next = best.upper_bound(damage - 3);  // the entry in front of it is the last compatible one
            result = std::max(result, total + (next == best.begin() ? 0 : std::prev(next)->second));
            best[damage] = result;
        }
        return result;
    }
};
