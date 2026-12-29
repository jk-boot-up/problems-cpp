#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class IsSubsequence {
public:
    bool isSubsequence(const std::string& s, const std::string& t) {
        std::vector<std::vector<int>> positions(26);
        for (int j = 0; j < std::ssize(t); ++j) positions[t[j] - 'a'].push_back(j);
        int next = 0;
        for (char c : s) {
            const std::vector<int>& places = positions[c - 'a'];
            auto place = std::lower_bound(places.begin(), places.end(), next);
            if (place == places.end()) return false;
            next = *place + 1;
        }
        return true;
    }
};
