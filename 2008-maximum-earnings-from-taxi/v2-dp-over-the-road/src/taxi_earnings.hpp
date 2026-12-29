#pragma once

#include <algorithm>
#include <vector>

class TaxiEarnings {
public:
    long long maxTaxiEarnings(int n, const std::vector<std::vector<int>>& rides) {
        std::vector<std::vector<std::vector<int>>> ending(n + 1);
        for (const std::vector<int>& r : rides) ending[r[1]].push_back(r);
        std::vector<long long> best(n + 1);
        for (int p = 1; p <= n; ++p) {
            best[p] = best[p - 1];
            for (const std::vector<int>& r : ending[p]) best[p] = std::max(best[p], best[r[0]] + p - r[0] + r[2]);
        }
        return best[n];
    }
};
