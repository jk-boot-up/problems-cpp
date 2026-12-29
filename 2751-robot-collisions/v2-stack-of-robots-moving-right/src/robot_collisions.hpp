#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <string>
#include <vector>

class RobotCollisions {
public:
    std::vector<int> survivedRobotsHealths(const std::vector<int>& positions, const std::vector<int>& healths,
                                           const std::string& directions) {
        int n = std::ssize(positions);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return positions[a] < positions[b]; });
        std::vector<int> health = healths;
        std::stack<int> right;
        for (int i : order) {
            if (directions[i] == 'R') {
                right.push(i);
                continue;
            }
            while (health[i] > 0 && !right.empty()) {
                int j = right.top(), a = health[i], b = health[j];
                health[i] = a > b ? a - 1 : 0;
                health[j] = b > a ? b - 1 : 0;
                if (health[j] == 0) right.pop();
            }
        }
        std::vector<int> out;
        for (int h : health)
            if (h > 0) out.push_back(h);
        return out;
    }
};
