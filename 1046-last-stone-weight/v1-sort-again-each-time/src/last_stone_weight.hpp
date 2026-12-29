#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LastStoneWeight {
public:
    int lastStoneWeight(const std::vector<int>& stones) {
        std::vector<int> list(stones.begin(), stones.end());
        while (std::ssize(list) > 1) {
            std::sort(list.begin(), list.end());
            const int last = list.back();
            list.pop_back();
            const int last2 = list.back();
            list.pop_back();
            int rest = last - last2;
            if (rest > 0) list.push_back(rest);
        }
        return list.empty() ? 0 : list.front();
    }
};
