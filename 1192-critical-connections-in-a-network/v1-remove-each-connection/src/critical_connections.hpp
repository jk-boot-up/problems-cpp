#pragma once

#include <stack>
#include <vector>

class CriticalConnections {
public:
    std::vector<std::vector<int>> criticalConnections(int n, const std::vector<std::vector<int>>& connections) {
        std::vector<std::vector<int>> adj(n);
        for (const std::vector<int>& c : connections) {
            adj[c[0]].push_back(c[1]);
            adj[c[1]].push_back(c[0]);
        }
        std::vector<std::vector<int>> critical;
        for (const std::vector<int>& c : connections) {
            std::vector<bool> seen(n);
            std::stack<int> stack;
            stack.push(0);
            seen[0] = true;
            int reached = 1;
            while (!stack.empty()) {
                int u = stack.top();
                stack.pop();
                for (int v : adj[u]) {
                    bool removed = (u == c[0] && v == c[1]) || (u == c[1] && v == c[0]);
                    if (removed || seen[v]) continue;
                    seen[v] = true;
                    ++reached;
                    stack.push(v);
                }
            }
            if (reached < n) critical.push_back(c);
        }
        return critical;
    }
};
