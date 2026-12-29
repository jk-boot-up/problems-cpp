#pragma once

#include <iterator>
#include <vector>

class TotalCostToHire {
public:
    long long totalCost(const std::vector<int>& costs, int k, int candidates) {
        std::vector<int> workers = costs;
        long long total = 0;
        while (k-- > 0) {
            int best = 0;
            for (int i = 1; i < std::ssize(workers); ++i) {
                bool candidate = i < candidates || i >= std::ssize(workers) - candidates;
                if (candidate && workers[i] < workers[best]) best = i;
            }
            total += workers[best];
            workers.erase(workers.begin() + best);
        }
        return total;
    }
};
