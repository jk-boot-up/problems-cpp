#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BestTeam {
public:
    int bestTeamScore(const std::vector<int>& scores, const std::vector<int>& ages) {
        int n = std::ssize(scores), best = 0;
        std::vector<std::vector<int>> players(n);
        for (int i = 0; i < n; ++i) players[i] = {ages[i], scores[i]};
        std::stable_sort(players.begin(), players.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] < b[1];
        });
        std::vector<int> team(n);
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < i; ++j)
                if (players[j][1] <= players[i][1]) team[i] = std::max(team[i], team[j]);
            team[i] += players[i][1];
            best = std::max(best, team[i]);
        }
        return best;
    }
};
