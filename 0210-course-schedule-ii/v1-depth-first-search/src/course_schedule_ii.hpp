#pragma once

#include <vector>

class CourseScheduleII {
    std::vector<std::vector<int>> needs;
    std::vector<int> state;  // 0 = new, 1 = in progress, 2 = done
    std::vector<int> order;
    int taken = 0;

public:
    std::vector<int> findOrder(int numCourses, const std::vector<std::vector<int>>& prerequisites) {
        needs = {};
        for (int i = 0; i < numCourses; ++i) needs.emplace_back();
        for (const std::vector<int>& p : prerequisites) needs[p[0]].push_back(p[1]);
        state = std::vector<int>(numCourses);
        order = std::vector<int>(numCourses);
        taken = 0;
        for (int c = 0; c < numCourses; ++c)
            if (!finish(c)) return {};
        return order;
    }

private:
    bool finish(int course) {
        if (state[course] > 0) return state[course] == 2;
        state[course] = 1;
        for (int need : needs[course])
            if (!finish(need)) return false;
        state[course] = 2;
        order[taken++] = course;
        return true;
    }
};
