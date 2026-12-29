#pragma once

#include <iterator>
#include <vector>

class LuckyInteger {
public:
    int findLucky(const std::vector<int>& arr) {
        std::vector<int> count(arr.size() + 1);
        for (int x : arr)
            if (x <= std::ssize(arr)) ++count[x];
        for (int v = std::ssize(arr); v > 0; --v)
            if (count[v] == v) return v;
        return -1;
    }
};
