#pragma once

#include <algorithm>
#include <climits>
#include <queue>
#include <vector>

class CountShortestPaths {
public:
    int countPaths(int n, const std::vector<std::vector<int>>& roads) {
        std::vector<std::vector<std::vector<int>>> next(n);
        for (const std::vector<int>& r : roads) {
            next[r[0]].push_back({r[1], r[2]});
            next[r[1]].push_back({r[0], r[2]});
        }
        std::vector<long long> time(n);
        std::vector<int> ways(n);
        std::fill(time.begin(), time.end(), LLONG_MAX);
        time[0] = 0;
        ways[0] = 1;
        auto queueOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(queueOrder)> queue(
            queueOrder);
        queue.push({0, 0});
        while (!queue.empty()) {
            std::vector<long long> p = queue.top();
            queue.pop();
            int node = static_cast<int>(p[1]);
            if (p[0] > time[node]) continue;
            for (const std::vector<int>& e : next[node]) {
                long long t = p[0] + e[1];
                if (t < time[e[0]]) {
                    time[e[0]] = t;
                    ways[e[0]] = ways[node];
                    queue.push({t, e[0]});
                } else if (t == time[e[0]]) ways[e[0]] = (ways[e[0]] + ways[node]) % 1'000'000'007;
            }
        }
        return ways[n - 1];
    }
};
