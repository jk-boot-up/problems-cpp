#pragma once

#include <vector>

class FindIfPathExists {
    std::vector<int> parent;
    std::vector<int> size;

public:
    bool validPath(int n, const std::vector<std::vector<int>>& edges, int source, int destination) {
        parent = std::vector<int>(n);
        size = std::vector<int>(n);
        for (int i = 0; i < n; ++i) {
            parent[i] = i;
            size[i] = 1;
        }
        for (const std::vector<int>& e : edges) union_(e[0], e[1]);
        return find(source) == find(destination);
    }

private:
    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    void union_(int a, int b) {
        int ra = find(a), rb = find(b);
        if (ra == rb) return;
        if (size[ra] < size[rb]) {
            int t = ra;
            ra = rb;
            rb = t;
        }
        parent[rb] = ra;
        size[ra] += size[rb];
    }
};
