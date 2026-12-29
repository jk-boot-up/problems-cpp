#pragma once

#include <iterator>
#include <vector>

class FindCenterOfStar {
public:
    int findCenter(const std::vector<std::vector<int>>& edges) {
        std::vector<int> degree(edges.size() + 2);
        for (const std::vector<int>& edge : edges) {
            ++degree[edge[0]];
            ++degree[edge[1]];
        }
        int center = 1;
        while (degree[center] < std::ssize(edges)) ++center;
        return center;
    }
};
