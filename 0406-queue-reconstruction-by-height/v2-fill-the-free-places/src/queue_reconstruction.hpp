#pragma once

#include <algorithm>
#include <vector>

class QueueReconstruction {
public:
    std::vector<std::vector<int>> reconstructQueue(std::vector<std::vector<int>> people) {
        std::sort(people.begin(), people.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] > b[1];
        });
        std::vector<std::vector<int>> queue(people.size());  // an empty vector is a free place
        for (const std::vector<int>& person : people) {
            int place = 0;
            for (int free = person[1]; free > 0 || !queue[place].empty(); ++place)
                if (queue[place].empty()) --free;
            queue[place] = person;
        }
        return queue;
    }
};
