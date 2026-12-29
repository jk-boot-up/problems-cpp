#pragma once

#include <iterator>
#include <vector>

class RedundantConnection {
    std::vector<int> parent;
    std::vector<int> size;

    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    std::vector<int> findRedundantConnection(const std::vector<std::vector<int>>& edges) {
        int n = std::ssize(edges);
        parent = std::vector<int>(n + 1);
        size = std::vector<int>(n + 1);
        for (int i = 0; i <= n; ++i) {
            parent[i] = i;
            size[i] = 1;
        }
        for (const std::vector<int>& e : edges) {
            int a = find(e[0]), b = find(e[1]);
            if (a == b) return e;
            if (size[a] < size[b]) {
                int t = a;
                a = b;
                b = t;
            }
            parent[b] = a;
            size[a] += size[b];
        }
        return {};
    }
};
