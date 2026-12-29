#pragma once

#include <iterator>
#include <vector>

class TwentyOneGame {
public:
    double new21Game(int n, int k, int maxPts) {
        std::vector<double> win(k + maxPts);
        for (int p = k; p < std::ssize(win); ++p) win[p] = p <= n ? 1 : 0;
        for (int p = k - 1; p >= 0; --p) {
            for (int draw = 1; draw <= maxPts; ++draw) win[p] += win[p + draw];
            win[p] /= maxPts;
        }
        return win[0];
    }
};
