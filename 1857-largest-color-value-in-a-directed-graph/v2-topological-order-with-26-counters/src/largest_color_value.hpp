#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <string>
#include <vector>

class LargestColorValue {
public:
    int largestPathValue(const std::string& colors, const std::vector<std::vector<int>>& edges) {
        int n = std::ssize(colors), done = 0, best = 0;
        std::vector<std::vector<int>> next(n);
        std::vector<int> open(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            ++open[e[1]];
        }
        std::vector<std::vector<int>> count(n, std::vector<int>(26));
        std::queue<int> queue;
        for (int i = 0; i < n; ++i)
            if (open[i] == 0) queue.push(i);
        while (!queue.empty()) {
            int u = queue.front();
            queue.pop();
            ++done;
            best = std::max(best, ++count[u][colors[u] - 'a']);
            for (int v : next[u]) {
                for (int c = 0; c < 26; ++c) count[v][c] = std::max(count[v][c], count[u][c]);
                if (--open[v] == 0) queue.push(v);
            }
        }
        return done == n ? best : -1;
    }
};
