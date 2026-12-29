#pragma once

#include <vector>

class ReorderRoutes {
public:
    int minReorder(int n, const std::vector<std::vector<int>>& connections) {
        std::vector<bool> reached(n);
        reached[0] = true;
        int count = 1, turned = 0;
        while (count < n) {
            for (const std::vector<int>& road : connections) {
                if (reached[road[0]] == reached[road[1]]) continue;
                if (reached[road[0]]) ++turned;
                reached[road[0]] = reached[road[1]] = true;
                ++count;
            }
        }
        return turned;
    }
};
