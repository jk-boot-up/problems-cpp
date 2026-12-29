#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class TwentyFourGame {
public:
    bool judgePoint24(const std::vector<int>& cards) { return solve({cards.begin(), cards.end()}); }

private:
    bool solve(const std::vector<double>& a) {
        int n = std::ssize(a);
        if (n == 1) return std::abs(a[0] - 24) < 1e-6;
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                std::vector<double> next;
                for (int k = 0; k < n; ++k) {
                    if (k != i && k != j) next.push_back(a[k]);
                }
                double x = a[i], y = a[j];
                std::vector<double> results = {x + y, x - y, y - x, x * y};
                if (y != 0) results.push_back(x / y);
                if (x != 0) results.push_back(y / x);
                for (double r : results) {
                    next.push_back(r);
                    if (solve(next)) return true;
                    next.pop_back();
                }
            }
        }
        return false;
    }
};
