#pragma once

#include <iterator>
#include <stack>
#include <vector>

#include "container_utils.hpp"

class KeysAndRooms {
public:
    bool canVisitAllRooms(const std::vector<std::vector<int>>& rooms) {
        std::vector<bool> seen(rooms.size());
        std::stack<int> stack;
        stack.push(0);
        seen[0] = true;
        int visited = 1;
        while (!stack.empty()) {
            for (int key : rooms[takeTop(stack)]) {
                if (!seen[key]) {
                    seen[key] = true;
                    ++visited;
                    stack.push(key);
                }
            }
        }
        return visited == std::ssize(rooms);
    }
};
