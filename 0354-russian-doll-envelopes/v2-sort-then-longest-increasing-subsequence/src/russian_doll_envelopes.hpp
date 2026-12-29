#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RussianDollEnvelopes {
public:
    int maxEnvelopes(const std::vector<std::vector<int>>& envelopes) {
        std::vector<std::vector<int>> e = envelopes;
        std::sort(e.begin(), e.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] > b[1];
        });
        std::vector<int> tails;  // tails[i]: smallest height that ends an increasing run of length i + 1
        for (const std::vector<int>& x : e) {
            auto at = std::lower_bound(tails.begin(), tails.end(), x[1]);
            if (at == tails.end()) tails.push_back(x[1]);
            else *at = x[1];
        }
        return std::ssize(tails);
    }
};
