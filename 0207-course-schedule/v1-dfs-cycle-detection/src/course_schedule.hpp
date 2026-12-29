#pragma once

#include <vector>

class CourseSchedule {
    std::vector<std::vector<int>> next;
    std::vector<int> state;  // 0 = unvisited, 1 = on the current path, 2 = done

public:
    bool canFinish(int numCourses, const std::vector<std::vector<int>>& prerequisites) {
        next = {};
        for (int i = 0; i < numCourses; ++i) next.emplace_back();
        for (const std::vector<int>& p : prerequisites) next[p[1]].push_back(p[0]);
        state = std::vector<int>(numCourses);
        for (int c = 0; c < numCourses; ++c) {
            if (hasCycle(c)) return false;
        }
        return true;
    }

private:
    bool hasCycle(int c) {
        if (state[c] == 1) return true;
        if (state[c] == 2) return false;
        state[c] = 1;
        for (int d : next[c]) {
            if (hasCycle(d)) return true;
        }
        state[c] = 2;
        return false;
    }
};
