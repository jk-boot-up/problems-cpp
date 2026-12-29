#pragma once

#include <iterator>
#include <vector>

class IsGraphBipartite {
public:
    bool isBipartite(const std::vector<std::vector<int>>& graph) {
        std::vector<int> parent(graph.size());
        for (int i = 0; i < std::ssize(parent); ++i) parent[i] = i;
        for (int node = 0; node < std::ssize(graph); ++node) {
            for (int next : graph[node]) {
                if (find(parent, node) == find(parent, next)) return false;
                parent[find(parent, next)] = find(parent, graph[node][0]);
            }
        }
        return true;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
