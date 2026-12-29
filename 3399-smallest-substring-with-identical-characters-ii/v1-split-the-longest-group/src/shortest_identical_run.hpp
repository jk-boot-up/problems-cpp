#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <string>
#include <utility>
#include <vector>

class ShortestIdenticalRun {
public:
    int minLength(const std::string& s, int numOps) {
        int n = std::ssize(s), odd = 0;
        for (int i = 0; i < n; ++i)
            if ((s[i] - '0') != i % 2) ++odd;
        if (std::min(odd, n - odd) <= numOps) return 1;
        // longest piece, group length, pieces
        auto groupsOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return b[0] > a[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(groupsOrder)> groups(groupsOrder);
        for (int i = 1, from = 0; i <= n; ++i) {
            if (i < n && s[i] == s[from]) continue;
            groups.push({i - from, i - from, 1});
            from = i;
        }
        while (numOps-- > 0) {
            std::vector<int> g = groups.top();
            groups.pop();
            ++g[2];
            g[0] = g[1] / g[2];
            groups.push(std::move(g));
        }
        return std::max(2, groups.top()[0]);
    }
};
