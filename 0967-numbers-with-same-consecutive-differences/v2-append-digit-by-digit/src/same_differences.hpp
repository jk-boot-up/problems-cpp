#pragma once

#include <vector>

class SameDifferences {
public:
    std::vector<int> numsSameConsecDiff(int n, int k) {
        std::vector<int> out;
        for (int first = 1; first <= 9; ++first) extend(first, n - 1, k, out);
        return out;
    }

private:
    void extend(int number, int left, int k, std::vector<int>& out) {
        if (left == 0) {
            out.push_back(number);
            return;
        }
        int last = number % 10;
        if (last - k >= 0) extend(10 * number + last - k, left - 1, k, out);
        if (k > 0 && last + k <= 9) extend(10 * number + last + k, left - 1, k, out);
    }
};
