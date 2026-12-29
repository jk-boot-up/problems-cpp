#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LuckyInteger {
public:
    int findLucky(const std::vector<int>& arr) {
        std::vector<int> a = arr;
        std::sort(a.begin(), a.end());
        for (int end = std::ssize(a) - 1; end >= 0;) {
            int start = end;
            while (start >= 0 && a[start] == a[end]) --start;
            if (end - start == a[end]) return a[end];
            end = start;
        }
        return -1;
    }
};
