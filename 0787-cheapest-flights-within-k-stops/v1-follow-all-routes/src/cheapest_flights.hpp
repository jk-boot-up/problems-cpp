#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class CheapestFlights {
public:
    int findCheapestPrice(int /* n */, const std::vector<std::vector<int>>& flights, int src, int dst, int k) {
        long long price = cheapest(flights, src, dst, k + 1);
        return price >= INT_MAX ? -1 : static_cast<int>(price);
    }

private:
    long long cheapest(const std::vector<std::vector<int>>& flights, int city, int dst, int left) {
        if (city == dst) return 0;
        long long best = INT_MAX;
        if (left == 0) return best;
        for (const std::vector<int>& f : flights)
            if (f[0] == city) best = std::min(best, f[2] + cheapest(flights, f[1], dst, left - 1));
        return best;
    }
};
