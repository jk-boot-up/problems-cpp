#pragma once

#include <set>
#include <vector>

class BlockPlacementQueries {
public:
    std::vector<bool> getResults(const std::vector<std::vector<int>>& queries) {
        std::set<int> obstacles;
        std::vector<bool> answers;
        for (const std::vector<int>& q : queries) {
            if (q[0] == 1) {
                obstacles.insert(q[1]);
                continue;
            }
            int last = 0;
            bool fits = false;
            for (int o : obstacles) {
                if (o > q[1]) break;
                fits = fits || o - last >= q[2];
                last = o;
            }
            answers.push_back(fits || q[1] - last >= q[2]);
        }
        return answers;
    }
};
