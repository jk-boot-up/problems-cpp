#pragma once

#include <vector>

class VerticesToReachAll {
public:
    std::vector<int> findSmallestSetOfVertices(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<bool> reached(n);
        for (const std::vector<int>& e : edges) reached[e[1]] = true;
        std::vector<int> out;
        for (int v = 0; v < n; ++v)
            if (!reached[v]) out.push_back(v);
        return out;
    }
};
