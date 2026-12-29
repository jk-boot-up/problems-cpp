#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class ProcessTasks {
public:
    std::vector<int> assignTasks(const std::vector<int>& servers, const std::vector<int>& tasks) {
        // weight, index
        auto freeOrder = [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] > b[0] : a[1] > b[1];
        };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(freeOrder)> free(freeOrder);
        // finish, index
        auto busyOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(busyOrder)> busy(
            busyOrder);
        for (int i = 0; i < std::ssize(servers); ++i) free.push({servers[i], i});
        std::vector<int> answer(tasks.size());
        long long time = 0;
        for (int j = 0; j < std::ssize(tasks); ++j) {
            time = std::max<long long>(time, j);
            if (free.empty()) time = std::max(time, busy.top()[0]);
            while (!busy.empty() && busy.top()[0] <= time) {
                int i = static_cast<int>(busy.top()[1]);
                busy.pop();
                free.push({servers[i], i});
            }
            answer[j] = free.top()[1];
            free.pop();
            busy.push({time + tasks[j], answer[j]});
        }
        return answer;
    }
};
