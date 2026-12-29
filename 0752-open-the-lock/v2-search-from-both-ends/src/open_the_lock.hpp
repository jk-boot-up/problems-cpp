#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_set.hpp"

class OpenTheLock {
public:
    int openLock(const std::vector<std::string>& deadends, const std::string& target) {
        MyHashSet<std::string> closed;
        for (const std::string& d : deadends) closed.insert(d);
        if (closed.contains("0000") || closed.contains(target)) return -1;
        if (target == "0000") return 0;
        MyHashSet<std::string> near;
        MyHashSet<std::string> far;
        near.insert("0000");
        far.insert(target);
        for (int turns = 1; !near.empty() && !far.empty(); ++turns) {
            if (std::ssize(near) > std::ssize(far)) {
                MyHashSet<std::string> t = near;
                near = far;
                far = t;
            }
            MyHashSet<std::string> next;
            for (const std::string& lock : near) {
                closed.insert(lock);
                for (int i = 0; i < 4; ++i) {
                    for (int d : std::vector<int>{1, 9}) {
                        char digit = static_cast<char>('0' + (lock[i] - '0' + d) % 10);
                        std::string turned = lock.substr(0, i) + digit + lock.substr(i + 1);
                        if (far.contains(turned)) return turns;
                        if (!closed.contains(turned)) next.insert(turned);
                    }
                }
            }
            near = next;
        }
        return -1;
    }
};
