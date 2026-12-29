#pragma once

#include <algorithm>
#include <functional>
#include <iterator>
#include <queue>
#include <set>
#include <utility>
#include <vector>

class BusiestServers {
public:
    std::vector<int> busiestServers(int k, const std::vector<int>& arrival, const std::vector<int>& load) {
        std::set<int> free;
        for (int s = 0; s < k; ++s) free.insert(s);
        using Job = std::pair<int, int>;  // end time, server
        std::priority_queue<Job, std::vector<Job>, std::greater<>> busy;
        std::vector<int> handled(k);
        int most = 0;
        for (int i = 0; i < std::ssize(arrival); ++i) {
            while (!busy.empty() && busy.top().first <= arrival[i]) {
                free.insert(busy.top().second);
                busy.pop();
            }
            if (free.empty()) continue;
            auto at = free.lower_bound(i % k);
            if (at == free.end()) at = free.begin();  // wrap around
            int server = *at;
            free.erase(at);
            busy.emplace(arrival[i] + load[i], server);
            most = std::max(most, ++handled[server]);
        }
        std::vector<int> out;
        for (int s = 0; s < k; ++s) {
            if (handled[s] == most) out.push_back(s);
        }
        return out;
    }
};
