#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class SingleThreadedCpu {
public:
    std::vector<int> getOrder(const std::vector<std::vector<int>>& tasks) {
        int n = std::ssize(tasks), next = 0;
        std::vector<int> byArrival(n);
        for (int i = 0; i < n; ++i) byArrival[i] = i;
        std::stable_sort(byArrival.begin(), byArrival.end(), [&](int a, int b) { return tasks[a][0] < tasks[b][0]; });
        auto readyOrder = [&](int a, int b) { return tasks[a][1] != tasks[b][1] ? tasks[a][1] > tasks[b][1] : a > b; };
        std::priority_queue<int, std::vector<int>, decltype(readyOrder)> ready(readyOrder);
        std::vector<int> order(n);
        long long time = 0;
        for (int done = 0; done < n;) {
            while (next < n && tasks[byArrival[next]][0] <= time) ready.push(byArrival[next++]);
            if (ready.empty()) {
                time = tasks[byArrival[next]][0];
                continue;
            }
            int task = ready.top();
            ready.pop();
            order[done++] = task;
            time += tasks[task][1];
        }
        return order;
    }
};
