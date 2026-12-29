#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <string>
#include <utility>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class AccountsMerge {
public:
    std::vector<std::vector<std::string>> accountsMerge(const std::vector<std::vector<std::string>>& accounts) {
        MyHashMap<std::string, std::vector<std::string>> graph;
        for (const std::vector<std::string>& account : accounts) {
            const std::string& first = account[1];
            for (int i = 1; i < std::ssize(account); ++i) {
                graph[first].push_back(account[i]);
                graph[account[i]].push_back(first);
            }
        }
        MyHashSet<std::string> seen;
        std::vector<std::vector<std::string>> merged;
        for (const std::vector<std::string>& account : accounts) {
            if (!seen.insert(account[1])) continue;
            std::vector<std::string> emails;
            std::stack<std::string> stack;
            stack.push(account[1]);
            while (!stack.empty()) {
                std::string email = stack.top();
                stack.pop();
                emails.push_back(email);
                for (const std::string& next : graph.at(email)) {
                    if (seen.insert(next)) stack.push(next);
                }
            }
            std::sort(emails.begin(), emails.end());
            emails.insert(emails.begin(), account[0]);
            merged.push_back(std::move(emails));
        }
        return merged;
    }
};
