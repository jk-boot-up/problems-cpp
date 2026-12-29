#pragma once

#include <stack>
#include <vector>

class ReorderRoutes {
public:
    int minReorder(int n, const std::vector<std::vector<int>>& connections) {
        std::vector<std::vector<std::vector<int>>> adj(n);
        for (const std::vector<int>& c : connections) {
            adj[c[0]].push_back({c[1], 1});  // original direction: away from c[0]
            adj[c[1]].push_back({c[0], 0});
        }
        std::vector<bool> seen(n);
        std::stack<int> stack;
        stack.push(0);
        seen[0] = true;
        int flips = 0;
        while (!stack.empty()) {
            int u = stack.top();
            stack.pop();
            for (const std::vector<int>& e : adj[u]) {
                if (!seen[e[0]]) {
                    seen[e[0]] = true;
                    flips += e[1];
                    stack.push(e[0]);
                }
            }
        }
        return flips;
    }
};
