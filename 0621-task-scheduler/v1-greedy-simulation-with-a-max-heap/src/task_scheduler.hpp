#pragma once

#include <queue>
#include <string>
#include <vector>

class TaskScheduler {
public:
    int leastInterval(const std::string& tasks, int n) {
        std::vector<int> count(26);
        for (char t : tasks) ++count[t - 'A'];
        std::priority_queue<int> heap;
        for (int c : count) {
            if (c > 0) heap.push(c);
        }
        int time = 0;
        while (!heap.empty()) {
            std::vector<int> left;
            int ran = 0;
            for (int i = 0; i <= n && !heap.empty(); ++i, ++ran) {
                int c = heap.top() - 1;
                heap.pop();
                if (c > 0) left.push_back(c);
            }
            for (int c : left) heap.push(c);
            time += heap.empty() ? ran : n + 1;
        }
        return time;
    }
};
