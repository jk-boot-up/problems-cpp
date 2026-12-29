#pragma once

#include <vector>

class CourseScheduleIV {
public:
    std::vector<bool> checkIfPrerequisite(int numCourses, const std::vector<std::vector<int>>& prerequisites,
                                          const std::vector<std::vector<int>>& queries) {
        std::vector<std::vector<bool>> reach(numCourses, std::vector<bool>(numCourses));
        for (const std::vector<int>& p : prerequisites) reach[p[0]][p[1]] = true;
        for (int k = 0; k < numCourses; ++k)
            for (int a = 0; a < numCourses; ++a)
                if (reach[a][k])
                    for (int b = 0; b < numCourses; ++b)
                        if (reach[k][b]) reach[a][b] = true;
        std::vector<bool> out;
        for (const std::vector<int>& q : queries) out.push_back(reach[q[0]][q[1]]);
        return out;
    }
};
