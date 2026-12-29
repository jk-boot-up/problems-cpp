#pragma once

#include <iterator>
#include <vector>

class PlusOne {
public:
    std::vector<int> plusOne(const std::vector<int>& digits) {
        std::vector<int> d = digits;
        for (int i = std::ssize(d) - 1; i >= 0; --i) {
            if (d[i] < 9) {
                ++d[i];
                return d;
            }
            d[i] = 0;
        }
        std::vector<int> out(d.size() + 1);
        out[0] = 1;
        return out;
    }
};
