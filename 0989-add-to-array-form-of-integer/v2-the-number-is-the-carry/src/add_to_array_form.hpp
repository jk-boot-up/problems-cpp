#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class AddToArrayForm {
public:
    std::vector<int> addToArrayForm(const std::vector<int>& num, int k) {
        std::vector<int> out;
        for (int i = std::ssize(num) - 1; i >= 0 || k > 0; --i) {
            if (i >= 0) k += num[i];
            out.push_back(k % 10);
            k /= 10;
        }
        std::reverse(out.begin(), out.end());
        return out;
    }
};
