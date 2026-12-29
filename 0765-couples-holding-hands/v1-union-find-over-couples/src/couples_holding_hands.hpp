#pragma once

#include <iterator>
#include <vector>

class CouplesHoldingHands {
public:
    int minSwapsCouples(const std::vector<int>& row) {
        std::vector<int> parent(std::ssize(row) / 2);
        for (int i = 0; i < std::ssize(parent); ++i) parent[i] = i;
        int swaps = 0;
        for (int i = 0; i < std::ssize(row); i += 2) {
            int a = find(parent, row[i] / 2), b = find(parent, row[i + 1] / 2);
            if (a == b) continue;
            parent[a] = b;
            ++swaps;
        }
        return swaps;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
