#pragma once

#include <queue>
#include <vector>

class MultiplicationTable {
public:
    int findKthNumber(int m, int n, int k) {
        // value, row
        auto nextOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(nextOrder)> next(nextOrder);
        for (int i = 1; i <= m; ++i) next.push({i, i});
        int value = 0;
        while (k-- > 0) {
            std::vector<int> e = next.top();
            next.pop();
            value = e[0];
            e[0] += e[1];
            if (e[0] <= e[1] * n) next.push(e);
        }
        return value;
    }
};
