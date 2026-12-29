#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class IPO {
public:
    int findMaximizedCapital(int k, int w, const std::vector<int>& profits, const std::vector<int>& capital) {
        int n = std::ssize(profits);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return capital[a] < capital[b]; });
        std::priority_queue<int> best;
        int next = 0;
        for (int round = 0; round < k; ++round) {
            while (next < n && capital[order[next]] <= w) best.push(profits[order[next++]]);
            if (best.empty()) break;
            w += best.top();
            best.pop();
        }
        return w;
    }
};
