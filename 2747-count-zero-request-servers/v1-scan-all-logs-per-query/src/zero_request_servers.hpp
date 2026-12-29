#pragma once

#include <iterator>
#include <vector>

class ZeroRequestServers {
public:
    std::vector<int> countServers(int n, const std::vector<std::vector<int>>& logs, int x,
                                  const std::vector<int>& queries) {
        std::vector<int> answer(queries.size());
        for (int i = 0; i < std::ssize(queries); ++i) {
            std::vector<bool> active(n + 1);
            answer[i] = n;
            for (const std::vector<int>& l : logs) {
                if (l[1] < queries[i] - x || l[1] > queries[i] || active[l[0]]) continue;
                active[l[0]] = true;
                --answer[i];
            }
        }
        return answer;
    }
};
