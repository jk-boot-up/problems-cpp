#pragma once

#include <climits>
#include <queue>
#include <vector>

class NetworkDelayTime {
public:
    int networkDelayTime(const std::vector<std::vector<int>>& times, int n, int k) {
        std::vector<std::vector<std::vector<int>>> graph(n + 1);
        for (const std::vector<int>& t : times) graph[t[0]].push_back({t[1], t[2]});
        std::vector<int> dist(n + 1, INT_MAX);
        dist[k] = 0;
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] > b[1]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        heap.push({k, 0});
        int settled = 0, latest = 0;
        std::vector<bool> done(n + 1);
        while (!heap.empty()) {
            std::vector<int> cur = heap.top();
            heap.pop();
            int u = cur[0];
            if (done[u]) continue;
            done[u] = true;
            ++settled;
            latest = cur[1];
            for (const std::vector<int>& e : graph[u]) {
                if (cur[1] + e[1] < dist[e[0]]) {
                    dist[e[0]] = cur[1] + e[1];
                    heap.push({e[0], dist[e[0]]});
                }
            }
        }
        return settled == n ? latest : -1;
    }
};
