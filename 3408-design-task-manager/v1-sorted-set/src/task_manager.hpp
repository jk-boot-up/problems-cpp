#pragma once

#include <set>
#include <vector>

#include "my_hash_map.hpp"

class TaskManager {
    struct Task {
        int priority;
        int id;
        int user;

        bool operator<(const Task& o) const { return priority != o.priority ? priority < o.priority : id < o.id; }
    };

    MyHashMap<int, Task> tasks;
    std::set<Task> order;  // the most urgent task is last

public:
    explicit TaskManager(const std::vector<std::vector<int>>& tasks) {
        for (const std::vector<int>& t : tasks) add(t[0], t[1], t[2]);
    }

    void add(int userId, int taskId, int priority) {
        Task task{priority, taskId, userId};
        tasks[taskId] = task;
        order.insert(task);
    }

    void edit(int taskId, int newPriority) {
        int user = tasks.at(taskId).user;
        rmv(taskId);
        add(user, taskId, newPriority);
    }

    void rmv(int taskId) {
        order.erase(tasks.at(taskId));
        tasks.erase(taskId);
    }

    int execTop() {
        if (order.empty()) return -1;
        Task top = *order.rbegin();
        rmv(top.id);
        return top.user;
    }
};
