#pragma once

#include <iterator>
#include <vector>

class AssignCookies {
public:
    int findContentChildren(const std::vector<int>& g, const std::vector<int>& s) {
        std::vector<bool> used(s.size());
        int content = 0;
        for (int greed : g) {
            int best = -1;
            for (int j = 0; j < std::ssize(s); ++j)
                if (!used[j] && s[j] >= greed && (best < 0 || s[j] < s[best])) best = j;
            if (best < 0) continue;
            used[best] = true;
            ++content;
        }
        return content;
    }
};
