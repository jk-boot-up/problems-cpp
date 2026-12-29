#pragma once

#include <iterator>
#include <queue>
#include <vector>

class LoudAndRich {
public:
    std::vector<int> loudAndRich(const std::vector<std::vector<int>>& richer, const std::vector<int>& quiet) {
        int n = std::ssize(quiet);
        std::vector<std::vector<int>> below;
        std::vector<int> waiting(n);
        std::vector<int> answer(n);
        for (int i = 0; i < n; ++i) {
            below.emplace_back();
            answer[i] = i;
        }
        for (const std::vector<int>& r : richer) {
            below[r[0]].push_back(r[1]);
            ++waiting[r[1]];
        }
        std::queue<int> ready;
        for (int i = 0; i < n; ++i)
            if (waiting[i] == 0) ready.push(i);
        while (!ready.empty()) {
            int x = ready.front();
            ready.pop();
            for (int y : below[x]) {
                if (quiet[answer[x]] < quiet[answer[y]]) answer[y] = answer[x];
                if (--waiting[y] == 0) ready.push(y);
            }
        }
        return answer;
    }
};
