#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <utility>

class ReverseStringTwo {
public:
    std::string reverseStr(const std::string& s, int k) {
        std::string c = s;
        for (int from = 0; from < std::ssize(c); from += 2 * k) {
            for (int i = from, j = std::min(from + k, static_cast<int>(c.size())) - 1; i < j; ++i, --j) {
                std::swap(c[i], c[j]);
            }
        }
        return c;
    }
};
