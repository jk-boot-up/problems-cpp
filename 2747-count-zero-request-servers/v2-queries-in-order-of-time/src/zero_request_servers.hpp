#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ZeroRequestServers {
public:
    std::vector<int> countServers(int n, const std::vector<std::vector<int>>& logs, int x,
                                  const std::vector<int>& queries) {
        std::vector<std::vector<int>> byTime = logs;
        std::stable_sort(byTime.begin(), byTime.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        std::vector<int> order(queries.size());
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return queries[a] < queries[b]; });
        std::vector<int> count(n + 1);
        std::vector<int> answer(queries.size());
        int from = 0, to = 0, active = 0;
        for (int i : order) {
            for (; to < std::ssize(byTime) && byTime[to][1] <= queries[i]; ++to)
                if (count[byTime[to][0]]++ == 0) ++active;
            for (; from < to && byTime[from][1] < queries[i] - x; ++from)
                if (--count[byTime[from][0]] == 0) --active;
            answer[i] = n - active;
        }
        return answer;
    }
};
