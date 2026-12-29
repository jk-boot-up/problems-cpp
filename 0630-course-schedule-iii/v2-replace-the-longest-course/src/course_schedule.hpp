#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class CourseSchedule {
public:
    int scheduleCourse(const std::vector<std::vector<int>>& courses) {
        std::vector<std::vector<int>> byDeadline = courses;
        std::stable_sort(byDeadline.begin(), byDeadline.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        std::priority_queue<int> taken;
        int time = 0;
        for (const std::vector<int>& c : byDeadline) {
            taken.push(c[0]);
            time += c[0];
            if (time > c[1]) {
                time -= taken.top();
                taken.pop();
            }
        }
        return std::ssize(taken);
    }
};
