#pragma once

#include <vector>

class VerticesToReachAll {
public:
    std::vector<int> findSmallestSetOfVertices(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<int> out;
        for (int v = 0; v < n; ++v) {
            bool reached = false;
            for (const std::vector<int>& e : edges) {
                if (e[1] != v) continue;
                reached = true;
                break;
            }
            if (!reached) out.push_back(v);
        }
        return out;
    }
};
