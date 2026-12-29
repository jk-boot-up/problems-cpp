#pragma once

#include <iterator>
#include <vector>

class ConnectableServers {
public:
    std::vector<int> countPairsOfConnectableServers(const std::vector<std::vector<int>>& edges, int signalSpeed) {
        int n = std::ssize(edges) + 1;
        std::vector<std::vector<std::vector<int>>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back({e[1], e[2]});
            graph[e[1]].push_back({e[0], e[2]});
        }
        std::vector<std::vector<int>> d(n, std::vector<int>(n));
        for (int i = 0; i < n; ++i) measure(graph, i, -1, 0, d[i]);
        std::vector<int> count(n);
        for (int c = 0; c < n; ++c) {
            for (int a = 0; a < n; ++a) {
                if (a == c || d[a][c] % signalSpeed != 0) continue;
                for (int b = a + 1; b < n; ++b)
                    if (b != c && d[c][b] % signalSpeed == 0 && d[a][c] + d[c][b] == d[a][b]) ++count[c];
            }
        }
        return count;
    }

private:
    void measure(const std::vector<std::vector<std::vector<int>>>& graph, int node, int parent, int distance,
                 std::vector<int>& row) {
        row[node] = distance;
        for (const std::vector<int>& e : graph[node])
            if (e[0] != parent) measure(graph, e[0], node, distance + e[1], row);
    }
};
