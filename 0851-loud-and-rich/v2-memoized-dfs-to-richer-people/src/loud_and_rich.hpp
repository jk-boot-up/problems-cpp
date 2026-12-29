#pragma once

#include <iterator>
#include <vector>

class LoudAndRich {
    std::vector<std::vector<int>> above;
    std::vector<int> quiet;
    std::vector<int> answer;

public:
    std::vector<int> loudAndRich(const std::vector<std::vector<int>>& richer, const std::vector<int>& quiet) {
        int n = std::ssize(quiet);
        this->quiet = quiet;
        above = {};
        for (int i = 0; i < n; ++i) above.emplace_back();
        for (const std::vector<int>& r : richer) above[r[1]].push_back(r[0]);
        answer.assign(n, -1);
        for (int i = 0; i < n; ++i) find(i);
        return answer;
    }

private:
    int find(int x) {
        if (answer[x] >= 0) return answer[x];
        answer[x] = x;
        for (int y : above[x])
            if (quiet[find(y)] < quiet[answer[x]]) answer[x] = answer[y];
        return answer[x];
    }
};
