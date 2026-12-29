#pragma once

#include <vector>

class FindCenterOfStar {
public:
    int findCenter(const std::vector<std::vector<int>>& edges) {
        int a = edges[0][0], b = edges[0][1];
        return a == edges[1][0] || a == edges[1][1] ? a : b;
    }
};
