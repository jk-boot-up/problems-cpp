#pragma once

#include <algorithm>
#include <functional>
#include <queue>
#include <vector>

class MeetingRoomsIII {
public:
    int mostBooked(int n, const std::vector<std::vector<int>>& meetings) {
        std::vector<std::vector<int>> m = meetings;
        std::stable_sort(m.begin(), m.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::priority_queue<int, std::vector<int>, std::greater<>> free;
        auto busyOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) {
            return a[0] != b[0] ? a[0] > b[0] : a[1] > b[1];
        };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(busyOrder)> busy(
            busyOrder);
        for (int i = 0; i < n; ++i) free.push(i);
        std::vector<int> count(n);
        for (const std::vector<int>& x : m) {
            while (!busy.empty() && busy.top()[0] <= x[0]) {
                free.push(static_cast<int>(busy.top()[1]));
                busy.pop();
            }
            int room;
            long long end = x[1];
            if (!free.empty()) {
                room = free.top();
                free.pop();
            } else {
                std::vector<long long> first = busy.top();
                busy.pop();
                room = static_cast<int>(first[1]);
                end = first[0] + x[1] - x[0];
            }
            ++count[room];
            busy.push({end, room});
        }
        int best = 0;
        for (int i = 1; i < n; ++i)
            if (count[i] > count[best]) best = i;
        return best;
    }
};
