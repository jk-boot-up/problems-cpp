#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class RankTeams {
public:
    std::string rankTeams(const std::vector<std::string>& votes) {
        std::vector<std::vector<int>> count(26, std::vector<int>(26));  // team, position -> votes
        for (const std::string& v : votes) {
            for (int p = 0; p < std::ssize(v); ++p) ++count[v[p] - 'A'][p];
        }
        std::string teams = votes[0];
        std::sort(teams.begin(), teams.end(), [&](char a, char b) {
            const std::vector<int>&x = count[a - 'A'], &y = count[b - 'A'];
            return x != y ? x > y : a < b;  // vectors compare position by position
        });
        return teams;
    }
};
