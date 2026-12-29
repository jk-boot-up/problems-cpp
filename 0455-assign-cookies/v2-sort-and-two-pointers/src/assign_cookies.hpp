#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class AssignCookies {
public:
    int findContentChildren(const std::vector<int>& g, const std::vector<int>& s) {
        std::vector<int> greed = g;
        std::vector<int> size = s;
        std::sort(greed.begin(), greed.end());
        std::sort(size.begin(), size.end());
        int child = 0;
        for (int j = 0; j < std::ssize(size) && child < std::ssize(greed); ++j)
            if (size[j] >= greed[child]) ++child;
        return child;
    }
};
