#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RefuelingStops {
public:
    int minRefuelStops(int target, int startFuel, const std::vector<std::vector<int>>& stations) {
        int n = std::ssize(stations);
        std::vector<long long> far(n + 1);
        far[0] = startFuel;
        for (int i = 0; i < n; ++i)
            for (int k = i; k >= 0; --k)
                if (far[k] >= stations[i][0]) far[k + 1] = std::max(far[k + 1], far[k] + stations[i][1]);
        for (int k = 0; k <= n; ++k)
            if (far[k] >= target) return k;
        return -1;
    }
};
