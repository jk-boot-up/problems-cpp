#pragma once

#include <iterator>
#include <vector>

class ConnectableServers {
    std::vector<std::vector<std::vector<int>>> graph;
    int speed = 0;

public:
    std::vector<int> countPairsOfConnectableServers(const std::vector<std::vector<int>>& edges, int signalSpeed) {
        int n = std::ssize(edges) + 1;
        speed = signalSpeed;
        graph.clear();
        for (int i = 0; i < n; ++i) graph.emplace_back();
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back({e[1], e[2]});
            graph[e[1]].push_back({e[0], e[2]});
        }
        std::vector<int> count(n);
        for (int c = 0; c < n; ++c) {
            int before = 0;
            for (const std::vector<int>& e : graph[c]) {
                int branch = fitting(e[0], c, e[1]);
                count[c] += before * branch;
                before += branch;
            }
        }
        return count;
    }

private:
    int fitting(int node, int parent, int distance) {
        int found = distance % speed == 0 ? 1 : 0;
        for (const std::vector<int>& e : graph[node])
            if (e[0] != parent) found += fitting(e[0], node, distance + e[1]);
        return found;
    }
};
