#pragma once

#include <queue>
#include <vector>

class CourseSchedule {
public:
    bool canFinish(int numCourses, const std::vector<std::vector<int>>& prerequisites) {
        std::vector<std::vector<int>> next(numCourses);
        std::vector<int> indegree(numCourses);
        for (const std::vector<int>& p : prerequisites) {
            next[p[1]].push_back(p[0]);
            ++indegree[p[0]];
        }
        std::queue<int> queue;
        for (int c = 0; c < numCourses; ++c)
            if (indegree[c] == 0) queue.push(c);
        int taken = 0;
        while (!queue.empty()) {
            int c = queue.front();
            queue.pop();
            ++taken;
            for (int d : next[c]) {
                if (--indegree[d] == 0) queue.push(d);
            }
        }
        return taken == numCourses;
    }
};
