#pragma once

#include <optional>
#include <queue>
#include <utility>
#include <vector>

#include "my_hash_map.hpp"

class TaskManager {
    struct Task {
        int user;
        int priority;
    };

    MyHashMap<int, Task> tasks;                     // taskId -> its current state
    std::priority_queue<std::pair<int, int>> heap;  // priority, taskId; may hold outdated entries

public:
    explicit TaskManager(const std::vector<std::vector<int>>& tasks) {
        for (const std::vector<int>& t : tasks) add(t[0], t[1], t[2]);
    }

    void add(int userId, int taskId, int priority) {
        tasks[taskId] = {userId, priority};
        heap.emplace(priority, taskId);
    }

    void edit(int taskId, int newPriority) { add(tasks.at(taskId).user, taskId, newPriority); }

    void rmv(int taskId) { tasks.erase(taskId); }

    int execTop() {
        while (!heap.empty()) {
            auto [priority, taskId] = heap.top();
            heap.pop();
            std::optional<Task> task = tasks.get(taskId);
            if (!task || task->priority != priority) continue;
            tasks.erase(taskId);
            return task->user;
        }
        return -1;
    }
};
