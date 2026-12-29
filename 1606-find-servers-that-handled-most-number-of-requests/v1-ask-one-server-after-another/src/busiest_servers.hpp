#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BusiestServers {
public:
    std::vector<int> busiestServers(int k, const std::vector<int>& arrival, const std::vector<int>& load) {
        std::vector<int> freeAt(k);
        std::vector<int> handled(k);
        int most = 0;
        for (int i = 0; i < std::ssize(arrival); ++i) {
            for (int step = 0; step < k; ++step) {
                int s = (i + step) % k;
                if (freeAt[s] > arrival[i]) continue;
                freeAt[s] = arrival[i] + load[i];
                most = std::max(most, ++handled[s]);
                break;
            }
        }
        std::vector<int> out;
        for (int s = 0; s < k; ++s)
            if (handled[s] == most) out.push_back(s);
        return out;
    }
};
