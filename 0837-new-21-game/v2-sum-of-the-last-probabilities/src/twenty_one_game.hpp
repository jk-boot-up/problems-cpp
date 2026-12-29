#pragma once

#include <vector>

class TwentyOneGame {
public:
    double new21Game(int n, int k, int maxPts) {
        if (k == 0) return 1;
        std::vector<double> reach(n + 1);
        reach[0] = 1;
        double window = 1, result = 0;
        for (int i = 1; i <= n; ++i) {
            reach[i] = window / maxPts;
            if (i < k) window += reach[i];
            else result += reach[i];
            if (i >= maxPts && i - maxPts < k) window -= reach[i - maxPts];
        }
        return result;
    }
};
