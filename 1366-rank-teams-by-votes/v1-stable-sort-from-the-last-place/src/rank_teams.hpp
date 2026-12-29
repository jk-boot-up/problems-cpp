#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class RankTeams {
public:
    std::string rankTeams(const std::vector<std::string>& votes) {
        int n = std::ssize(votes[0]);
        std::vector<std::vector<int>> count(26, std::vector<int>(n));
        for (const std::string& v : votes)
            for (int p = 0; p < n; ++p) ++count[v[p] - 'A'][p];
        std::vector<char> teams;
        for (char c : votes[0]) teams.push_back(c);
        std::sort(teams.begin(), teams.end());
        for (int p = n - 1; p >= 0; --p) {
            int place = p;
            std::stable_sort(teams.begin(), teams.end(),
                             [&](char a, char b) { return -count[a - 'A'][place] < -count[b - 'A'][place]; });
        }
        std::string out;
        for (char c : teams) out += c;
        return out;
    }
};
