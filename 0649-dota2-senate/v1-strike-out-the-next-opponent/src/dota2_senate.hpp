#pragma once

#include <iterator>
#include <string>
#include <vector>

class Dota2Senate {
public:
    std::string predictPartyVictory(const std::string& senate) {
        int n = std::ssize(senate);
        std::vector<bool> banned(n);
        for (int i = 0;; i = (i + 1) % n) {
            if (banned[i]) continue;
            int j = (i + 1) % n;
            while (j != i && (banned[j] || senate[j] == senate[i])) j = (j + 1) % n;
            if (j == i) return senate[i] == 'R' ? std::string("Radiant") : "Dire";
            banned[j] = true;
        }
    }
};
