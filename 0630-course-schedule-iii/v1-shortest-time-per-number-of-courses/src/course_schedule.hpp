#pragma once

#include <algorithm>
#include <vector>

class CourseSchedule {
public:
    int scheduleCourse(const std::vector<std::vector<int>>& courses) {
        std::vector<std::vector<int>> byDeadline = courses;
        std::stable_sort(byDeadline.begin(), byDeadline.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        std::vector<int> finish(courses.size() + 1);
        int most = 0;
        for (const std::vector<int>& c : byDeadline) {
            for (int k = most; k >= 0; --k) {
                int end = finish[k] + c[0];
                if (end > c[1]) continue;
                if (k == most) finish[++most] = end;
                else finish[k + 1] = std::min(finish[k + 1], end);
            }
        }
        return most;
    }
};
