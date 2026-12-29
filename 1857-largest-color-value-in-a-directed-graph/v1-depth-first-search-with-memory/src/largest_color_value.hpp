#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class LargestColorValue {
    std::vector<std::vector<int>> next;
    std::vector<std::vector<int>> count;
    std::vector<int> state;  // 0 new, 1 on the path, 2 finished

public:
    int largestPathValue(const std::string& colors, const std::vector<std::vector<int>>& edges) {
        int n = std::ssize(colors), best = 0;
        next = {};
        for (int i = 0; i < n; ++i) next.emplace_back();
        for (const std::vector<int>& e : edges) next[e[0]].push_back(e[1]);
        count = std::vector<std::vector<int>>(n, std::vector<int>(26));
        state = std::vector<int>(n);
        for (int u = 0; u < n; ++u) {
            if (!visit(u, colors)) return -1;
            for (int c : count[u]) best = std::max(best, c);
        }
        return best;
    }

private:
    bool visit(int u, const std::string& colors) {
        if (state[u] > 0) return state[u] == 2;
        state[u] = 1;
        for (int v : next[u]) {
            if (!visit(v, colors)) return false;
            for (int c = 0; c < 26; ++c) count[u][c] = std::max(count[u][c], count[v][c]);
        }
        ++count[u][colors[u] - 'a'];
        state[u] = 2;
        return true;
    }
};
