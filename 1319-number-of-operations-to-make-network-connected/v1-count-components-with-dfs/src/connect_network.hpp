#pragma once

#include <iterator>
#include <stack>
#include <vector>

#include "container_utils.hpp"

class ConnectNetwork {
public:
    int makeConnected(int n, const std::vector<std::vector<int>>& connections) {
        if (std::ssize(connections) < n - 1) return -1;
        std::vector<std::vector<int>> adj(n);
        for (const std::vector<int>& c : connections) {
            adj[c[0]].push_back(c[1]);
            adj[c[1]].push_back(c[0]);
        }
        std::vector<bool> seen(n);
        int parts = 0;
        std::stack<int> stack;
        for (int i = 0; i < n; ++i) {
            if (seen[i]) continue;
            ++parts;
            seen[i] = true;
            stack.push(i);
            while (!stack.empty()) {
                for (int y : adj[takeTop(stack)]) {
                    if (seen[y]) continue;
                    seen[y] = true;
                    stack.push(y);
                }
            }
        }
        return parts - 1;
    }
};
