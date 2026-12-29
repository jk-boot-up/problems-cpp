#pragma once

#include <iterator>
#include <vector>

class IPO {
public:
    int findMaximizedCapital(int k, int w, const std::vector<int>& profits, const std::vector<int>& capital) {
        std::vector<bool> done(profits.size());
        for (int round = 0; round < k; ++round) {
            int best = -1;
            for (int i = 0; i < std::ssize(profits); ++i)
                if (!done[i] && capital[i] <= w && (best < 0 || profits[i] > profits[best])) best = i;
            if (best < 0) break;
            done[best] = true;
            w += profits[best];
        }
        return w;
    }
};
