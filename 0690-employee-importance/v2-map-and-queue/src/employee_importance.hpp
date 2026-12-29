#pragma once

#include <queue>
#include <vector>

#include "my_hash_map.hpp"

class EmployeeImportance {
public:
    struct Employee {
        int id;
        int importance;
        std::vector<int> subordinates;

        Employee(int id, int importance, const std::vector<int>& subordinates)
            : id(id), importance(importance), subordinates(subordinates) {}
    };

    int getImportance(const std::vector<Employee*>& employees, int id) {
        MyHashMap<int, Employee*> byId;
        for (Employee* e : employees) byId[e->id] = e;
        std::queue<int> queue;
        queue.push(id);
        int total = 0;
        while (!queue.empty()) {
            Employee* e = byId.at(queue.front());
            queue.pop();
            total += e->importance;
            for (int subordinate : e->subordinates) queue.push(subordinate);
        }
        return total;
    }
};
