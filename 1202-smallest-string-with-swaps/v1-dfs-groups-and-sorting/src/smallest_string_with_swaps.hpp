#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class SmallestStringWithSwaps {
public:
    std::string smallestStringWithSwaps(const std::string& s, const std::vector<std::vector<int>>& pairs) {
        int n = std::ssize(s);
        std::vector<std::vector<int>> adj(n);
        for (const std::vector<int>& p : pairs) {
            adj[p[0]].push_back(p[1]);
            adj[p[1]].push_back(p[0]);
        }
        std::string out(n, '\0');
        std::vector<bool> seen(n);
        for (int i = 0; i < n; ++i) {
            if (seen[i]) continue;
            std::vector<int> group = {i};
            seen[i] = true;
            for (int k = 0; k < std::ssize(group); ++k) {
                for (int j : adj[group[k]]) {
                    if (seen[j]) continue;
                    seen[j] = true;
                    group.push_back(j);
                }
            }
            std::vector<char> letters;
            for (int j : group) letters.push_back(s[j]);
            std::sort(group.begin(), group.end());
            std::sort(letters.begin(), letters.end());
            for (int k = 0; k < std::ssize(group); ++k) out[group[k]] = letters[k];
        }
        return out;
    }
};
