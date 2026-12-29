#pragma once

#include <algorithm>
#include <vector>

class SumOfDistances {
public:
    std::vector<int> sumOfDistancesInTree(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        std::vector<int> parent(n);
        std::vector<int> order(n);
        std::vector<int> size(n);
        std::vector<int> answer(n);
        parent[0] = -1;
        for (int i = 0, found = 1; i < n; ++i) {
            for (int child : next[order[i]]) {
                if (child == parent[order[i]]) continue;
                parent[child] = order[i];
                order[found++] = child;
            }
        }
        std::fill(size.begin(), size.end(), 1);
        for (int i = n - 1; i > 0; --i) {
            size[parent[order[i]]] += size[order[i]];
            answer[0] += size[order[i]];  // each node of this subtree uses the edge to the parent
        }
        for (int i = 1; i < n; ++i) answer[order[i]] = answer[parent[order[i]]] + n - 2 * size[order[i]];
        return answer;
    }
};
