#pragma once

#include <vector>

class CourseScheduleIV {
public:
    std::vector<bool> checkIfPrerequisite(int numCourses, const std::vector<std::vector<int>>& prerequisites,
                                          const std::vector<std::vector<int>>& queries) {
        std::vector<std::vector<int>> later(numCourses);
        for (const std::vector<int>& p : prerequisites) later[p[0]].push_back(p[1]);
        std::vector<bool> out;
        for (const std::vector<int>& q : queries) {
            std::vector<bool> seen(numCourses);
            out.push_back(reaches(later, q[0], q[1], seen));
        }
        return out;
    }

private:
    bool reaches(const std::vector<std::vector<int>>& later, int from, int to, std::vector<bool>& seen) {
        if (from == to) return true;
        seen[from] = true;
        for (int next : later[from])
            if (!seen[next] && reaches(later, next, to, seen)) return true;
        return false;
    }
};
