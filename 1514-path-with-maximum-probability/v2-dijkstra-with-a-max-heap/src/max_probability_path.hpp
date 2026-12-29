#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class MaxProbabilityPath {
public:
    double maxProbability(int n, const std::vector<std::vector<int>>& edges, const std::vector<double>& succProb,
                          int start, int end) {
        int m = std::ssize(edges);
        std::vector<int> head(n);
        std::vector<int> next(2 * m);
        std::vector<int> to(2 * m);
        std::vector<double> prob(2 * m);
        std::fill(head.begin(), head.end(), -1);
        for (int i = 0; i < m; ++i)
            for (int side = 0; side < 2; ++side) {
                int e = 2 * i + side, u = edges[i][side], v = edges[i][1 - side];
                to[e] = v;
                prob[e] = succProb[i];
                next[e] = head[u];
                head[u] = e;
            }
        std::vector<double> best(n);
        best[start] = 1;
        auto heapOrder = [](const std::vector<double>& a, const std::vector<double>& b) { return b[0] > a[0]; };
        std::priority_queue<std::vector<double>, std::vector<std::vector<double>>, decltype(heapOrder)> heap(heapOrder);
        heap.push({1, static_cast<double>(start)});
        while (!heap.empty()) {
            std::vector<double> top = heap.top();
            heap.pop();
            int u = static_cast<int>(top[1]);
            if (top[0] < best[u]) continue;
            if (u == end) return top[0];
            for (int e = head[u]; e != -1; e = next[e]) {
                double p = top[0] * prob[e];
                if (p > best[to[e]]) {
                    best[to[e]] = p;
                    heap.push({p, static_cast<double>(to[e])});
                }
            }
        }
        return 0;
    }
};
