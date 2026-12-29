#pragma once

#include <queue>
#include <vector>

class PowerGridMaintenance {
public:
    std::vector<int> processQueries(int c, const std::vector<std::vector<int>>& connections,
                                    const std::vector<std::vector<int>>& queries) {
        std::vector<std::vector<int>> near(c + 1);
        for (const std::vector<int>& e : connections) {
            near[e[0]].push_back(e[1]);
            near[e[1]].push_back(e[0]);
        }
        std::vector<bool> offline(c + 1);
        std::vector<int> answers;
        for (const std::vector<int>& q : queries) {
            if (q[0] == 2) offline[q[1]] = true;
            else answers.push_back(offline[q[1]] ? smallest(near, offline, q[1]) : q[1]);
        }
        return answers;
    }

private:
    int smallest(const std::vector<std::vector<int>>& near, const std::vector<bool>& offline, int start) {
        std::vector<bool> seen(offline.size());
        std::queue<int> queue;
        queue.push(start);
        seen[start] = true;
        int best = -1;
        while (!queue.empty()) {
            int x = queue.front();
            queue.pop();
            if (!offline[x] && (best < 0 || x < best)) best = x;
            for (int y : near[x]) {
                if (seen[y]) continue;
                seen[y] = true;
                queue.push(y);
            }
        }
        return best;
    }
};
