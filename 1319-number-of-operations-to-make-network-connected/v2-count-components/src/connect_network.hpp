#pragma once

#include <iterator>
#include <vector>

class ConnectNetwork {
public:
    int makeConnected(int n, const std::vector<std::vector<int>>& connections) {
        if (std::ssize(connections) < n - 1) return -1;
        std::vector<int> parent(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        int parts = n;
        for (const std::vector<int>& c : connections) {
            int a = find(parent, c[0]), b = find(parent, c[1]);
            if (a == b) continue;
            parent[a] = b;
            --parts;
        }
        return parts - 1;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
