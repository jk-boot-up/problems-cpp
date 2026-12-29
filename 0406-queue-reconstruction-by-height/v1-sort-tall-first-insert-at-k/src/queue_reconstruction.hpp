#pragma once

#include <algorithm>
#include <vector>

class QueueReconstruction {
public:
    std::vector<std::vector<int>> reconstructQueue(const std::vector<std::vector<int>>& people) {
        std::vector<std::vector<int>> p = people;
        std::stable_sort(p.begin(), p.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? b[0] < a[0] : a[1] < b[1];
        });
        std::vector<std::vector<int>> queue;
        for (const std::vector<int>& person : p) queue.insert(queue.begin() + person[1], person);
        return queue;
    }
};
