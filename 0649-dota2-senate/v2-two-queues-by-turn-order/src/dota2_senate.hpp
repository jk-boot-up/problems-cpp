#pragma once

#include <iterator>
#include <queue>
#include <string>

class Dota2Senate {
public:
    std::string predictPartyVictory(const std::string& senate) {
        int n = std::ssize(senate);
        std::queue<int> r;
        std::queue<int> d;
        for (int i = 0; i < n; ++i) {
            if (senate[i] == 'R') r.push(i);
            else d.push(i);
        }
        while (!r.empty() && !d.empty()) {
            int a = r.front();
            r.pop();
            int b = d.front();
            d.pop();
            if (a < b) r.push(a + n);
            else d.push(b + n);
        }
        return r.empty() ? std::string("Dire") : "Radiant";
    }
};
