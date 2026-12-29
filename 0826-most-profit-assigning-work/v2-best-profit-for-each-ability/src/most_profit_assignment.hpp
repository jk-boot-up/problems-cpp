#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MostProfitAssignment {
public:
    int maxProfitAssignment(const std::vector<int>& difficulty, const std::vector<int>& profit,
                            const std::vector<int>& worker) {
        int max = 0;
        for (int w : worker) max = std::max(max, w);
        std::vector<int> best(max + 1);
        for (int i = 0; i < std::ssize(profit); ++i)
            if (difficulty[i] <= max) best[difficulty[i]] = std::max(best[difficulty[i]], profit[i]);
        for (int d = 1; d <= max; ++d) best[d] = std::max(best[d], best[d - 1]);
        int total = 0;
        for (int w : worker) total += best[w];
        return total;
    }
};
