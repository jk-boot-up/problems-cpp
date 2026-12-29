#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinCostForTickets {
    inline static const std::vector<int> LENGTH = {1, 7, 30};

public:
    int mincostTickets(const std::vector<int>& days, const std::vector<int>& costs) { return from(days, costs, 0); }

private:
    int from(const std::vector<int>& days, const std::vector<int>& costs, int i) {
        if (i == std::ssize(days)) return 0;
        int best = INT_MAX;
        for (int k = 0; k < 3; ++k) {
            int j = i;
            while (j < std::ssize(days) && days[j] < days[i] + LENGTH[k]) ++j;
            best = std::min(best, costs[k] + from(days, costs, j));
        }
        return best;
    }
};
