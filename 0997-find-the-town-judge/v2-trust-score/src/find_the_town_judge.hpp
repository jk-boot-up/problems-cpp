#pragma once

#include <vector>

class FindTheTownJudge {
public:
    int findJudge(int n, const std::vector<std::vector<int>>& trust) {
        std::vector<int> score(n + 1);
        for (const std::vector<int>& t : trust) {
            --score[t[0]];
            ++score[t[1]];
        }
        for (int p = 1; p <= n; ++p) {
            if (score[p] == n - 1) return p;
        }
        return -1;
    }
};
