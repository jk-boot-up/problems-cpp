#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class RobotCollisions {
public:
    std::vector<int> survivedRobotsHealths(const std::vector<int>& positions, const std::vector<int>& healths,
                                           const std::string& directions) {
        std::vector<int> line;
        for (int i = 0; i < std::ssize(positions); ++i) line.push_back(i);
        std::stable_sort(line.begin(), line.end(), [&](int a, int b) { return positions[a] < positions[b]; });
        std::vector<int> health = healths;
        for (int k = 0; k + 1 < std::ssize(line);) {
            int a = line[k], b = line[k + 1];
            if (directions[a] != 'R' || directions[b] != 'L') {
                ++k;
                continue;
            }
            if (health[a] == health[b]) {
                line.erase(line.begin() + k + 1);
                line.erase(line.begin() + k);
            } else {
                int winner = health[a] > health[b] ? a : b;
                --health[winner];
                line.erase(line.begin() + (winner == a ? k + 1 : k));
            }
            k = 0;
        }
        std::sort(line.begin(), line.end());
        std::vector<int> out;
        for (int i : line) out.push_back(health[i]);
        return out;
    }
};
