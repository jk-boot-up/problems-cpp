#pragma once

#include <algorithm>
#include <functional>
#include <queue>
#include <stack>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class ReconstructItinerary {
    using MinHeap = std::priority_queue<std::string, std::vector<std::string>, std::greater<>>;

public:
    std::vector<std::string> findItinerary(const std::vector<std::vector<std::string>>& tickets) {
        MyHashMap<std::string, MinHeap> graph;
        for (const std::vector<std::string>& t : tickets) graph[t[0]].push(t[1]);
        std::vector<std::string> route;
        std::stack<std::string> stack;
        stack.push("JFK");
        while (!stack.empty()) {
            MinHeap& next = graph[stack.top()];
            if (!next.empty()) {
                stack.push(next.top());
                next.pop();
            } else {
                route.push_back(stack.top());
                stack.pop();
            }
        }
        std::reverse(route.begin(), route.end());
        return route;
    }
};
