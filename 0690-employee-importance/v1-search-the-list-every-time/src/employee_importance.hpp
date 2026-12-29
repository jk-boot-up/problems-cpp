#pragma once

#include <vector>

class EmployeeImportance {
public:
    struct Employee {
        int id = 0;
        int importance = 0;
        std::vector<int> subordinates;

        Employee(int id, int importance, const std::vector<int>& subordinates)
            : id(id), importance(importance), subordinates(subordinates) {}
    };

    int getImportance(const std::vector<Employee*>& employees, int id) {
        int total = 0;
        for (Employee* e : employees) {
            if (e->id != id) continue;
            total = e->importance;
            for (int below : e->subordinates) total += getImportance(employees, below);
        }
        return total;
    }
};
