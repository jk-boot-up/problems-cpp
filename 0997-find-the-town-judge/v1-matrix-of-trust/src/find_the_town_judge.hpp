#pragma once

#include <vector>

class FindTheTownJudge {
public:
    int findJudge(int n, const std::vector<std::vector<int>>& trust) {
        std::vector<std::vector<bool>> trusts(n + 1, std::vector<bool>(n + 1));
        for (const std::vector<int>& t : trust) trusts[t[0]][t[1]] = true;
        for (int judge = 1; judge <= n; ++judge) {
            bool fits = true;
            for (int other = 1; other <= n; ++other)
                if (other != judge && (trusts[judge][other] || !trusts[other][judge])) fits = false;
            if (fits) return judge;
        }
        return -1;
    }
};
