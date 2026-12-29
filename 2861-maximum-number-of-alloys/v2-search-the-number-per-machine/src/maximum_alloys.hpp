#pragma once

#include <algorithm>
#include <vector>

class MaximumAlloys {
public:
    int maxNumberOfAlloys(int n, int /* k */, int budget, const std::vector<std::vector<int>>& composition,
                          const std::vector<int>& stock, const std::vector<int>& cost) {
        int best = 0;
        for (const std::vector<int>& machine : composition) {
            int lo = best, hi = stock.front() + budget;
            while (lo < hi) {
                int alloys = lo + (hi - lo + 1) / 2;
                long long price = 0;
                for (int j = 0; j < n && price <= budget; ++j) {
                    long long missing = static_cast<long long>(alloys) * machine[j] - stock[j];
                    price += std::max(0LL, missing) * cost[j];
                }
                if (price <= budget) lo = alloys;
                else hi = alloys - 1;
            }
            best = lo;
        }
        return best;
    }
};
