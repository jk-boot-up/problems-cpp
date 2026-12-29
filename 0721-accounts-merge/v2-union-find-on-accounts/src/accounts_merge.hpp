#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class AccountsMerge {
public:
    std::vector<std::vector<std::string>> accountsMerge(const std::vector<std::vector<std::string>>& accounts) {
        int n = std::ssize(accounts);
        std::vector<int> parent(n);
        std::iota(parent.begin(), parent.end(), 0);
        MyHashMap<std::string, int> owner;
        for (int i = 0; i < n; ++i) {
            for (int j = 1; j < std::ssize(accounts[i]); ++j) {
                const std::string& email = accounts[i][j];
                if (!owner.putIfAbsent(email, i)) parent[find(parent, i)] = find(parent, owner.at(email));
            }
        }
        std::vector<std::vector<std::string>> groups(n);
        for (const auto& e : owner) groups[find(parent, e.value)].push_back(e.key);
        std::vector<std::vector<std::string>> merged;
        for (int i = 0; i < n; ++i) {
            std::vector<std::string>& emails = groups[i];
            if (emails.empty()) continue;
            std::sort(emails.begin(), emails.end());
            emails.insert(emails.begin(), accounts[i][0]);
            merged.push_back(emails);
        }
        return merged;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
