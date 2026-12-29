#pragma once

#include <algorithm>
#include <vector>

class ValidSquare {
public:
    bool validSquare(const std::vector<int>& p1, const std::vector<int>& p2, const std::vector<int>& p3,
                     const std::vector<int>& p4) {
        std::vector<int> d = {square(p1, p2), square(p1, p3), square(p1, p4),
                              square(p2, p3), square(p2, p4), square(p3, p4)};
        std::sort(d.begin(), d.end());
        return d[0] > 0 && d[0] == d[3] && d[4] == 2 * d[0] && d[5] == 2 * d[0];
    }

private:
    int square(const std::vector<int>& a, const std::vector<int>& b) {
        int x = a[0] - b[0], y = a[1] - b[1];
        return x * x + y * y;
    }
};
