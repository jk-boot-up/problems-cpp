#pragma once

#include <algorithm>
#include <vector>

class ValidSquare {
public:
    bool validSquare(const std::vector<int>& p1, const std::vector<int>& p2, const std::vector<int>& p3,
                     const std::vector<int>& p4) {
        std::vector<std::vector<int>> p = {p1, p2, p3, p4};
        std::stable_sort(p.begin(), p.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] < b[1];
        });
        int side = square(p[0], p[1]);
        return side > 0 && side == square(p[1], p[3]) && side == square(p[3], p[2]) && side == square(p[2], p[0]) &&
               square(p[0], p[3]) == square(p[1], p[2]);
    }

private:
    int square(const std::vector<int>& a, const std::vector<int>& b) {
        int x = a[0] - b[0], y = a[1] - b[1];
        return x * x + y * y;
    }
};
