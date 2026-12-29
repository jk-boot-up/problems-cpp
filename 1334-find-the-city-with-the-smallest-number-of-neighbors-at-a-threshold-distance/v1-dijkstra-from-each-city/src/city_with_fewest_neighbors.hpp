#pragma once

#include <queue>
#include <vector>

class CityWithFewestNeighbors {
public:
    int findTheCity(int n, const std::vector<std::vector<int>>& edges, int distanceThreshold) {
        std::vector<std::vector<std::vector<int>>> roads(n);
        for (const std::vector<int>& e : edges) {
            roads[e[0]].push_back({e[1], e[2]});
            roads[e[1]].push_back({e[0], e[2]});
        }
        int best = -1, fewest = n;
        for (int i = 0; i < n; ++i) {
            int near = reachable(roads, i, distanceThreshold);
            if (near <= fewest) {
                fewest = near;
                best = i;
            }
        }
        return best;
    }

private:
    int reachable(const std::vector<std::vector<std::vector<int>>>& roads, int start, int limit) {
        std::vector<bool> done(roads.size());
        auto queueOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] > b[1]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(queueOrder)> queue(queueOrder);
        queue.push({start, 0});
        int found = -1;  // the start itself does not count
        while (!queue.empty()) {
            std::vector<int> top = queue.top();
            queue.pop();
            if (done[top[0]]) continue;
            done[top[0]] = true;
            ++found;
            for (const std::vector<int>& road : roads[top[0]])
                if (!done[road[0]] && top[1] + road[1] <= limit) queue.push({road[0], top[1] + road[1]});
        }
        return found;
    }
};
