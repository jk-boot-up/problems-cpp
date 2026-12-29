#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class SortPeople {
public:
    std::vector<std::string> sortPeople(const std::vector<std::string>& names, const std::vector<int>& heights) {
        std::vector<int> order(names.size());
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return -heights[a] < -heights[b]; });
        std::vector<std::string> out(names.size());
        for (int i = 0; i < std::ssize(out); ++i) out[i] = names[order[i]];
        return out;
    }
};
