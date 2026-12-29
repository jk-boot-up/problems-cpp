#pragma once

#include <iterator>
#include <vector>

class AllPathsSourceTarget {
public:
    std::vector<std::vector<int>> allPathsSourceTarget(const std::vector<std::vector<int>>& graph) {
        std::vector<std::vector<int>> out;
        std::vector<int> path = {0};
        dfs(graph, 0, path, out);
        return out;
    }

private:
    void dfs(const std::vector<std::vector<int>>& graph, int u, std::vector<int>& path,
             std::vector<std::vector<int>>& out) {
        if (u == std::ssize(graph) - 1) {
            out.push_back(path);
            return;
        }
        for (int v : graph[u]) {
            path.push_back(v);
            dfs(graph, v, path, out);
            path.pop_back();
        }
    }
};
