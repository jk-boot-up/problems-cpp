#pragma once

#include <iterator>
#include <vector>

class PowerGridMaintenance {
public:
    std::vector<int> processQueries(int c, const std::vector<std::vector<int>>& connections,
                                    const std::vector<std::vector<int>>& queries) {
        std::vector<int> parent(c + 1);
        std::vector<int> next(c + 1);
        std::vector<std::vector<int>> members;
        for (int i = 0; i <= c; ++i) {
            parent[i] = i;
            members.emplace_back();
        }
        for (const std::vector<int>& e : connections) parent[find(parent, e[0])] = find(parent, e[1]);
        for (int i = 1; i <= c; ++i) members[find(parent, i)].push_back(i);
        std::vector<bool> offline(c + 1);
        std::vector<int> answers;
        for (const std::vector<int>& q : queries) {
            int x = q[1];
            if (q[0] == 2) offline[x] = true;
            else if (!offline[x]) answers.push_back(x);
            else {
                int grid = find(parent, x);
                const std::vector<int>& list = members[grid];
                while (next[grid] < std::ssize(list) && offline[list[next[grid]]]) ++next[grid];
                answers.push_back(next[grid] < std::ssize(list) ? list[next[grid]] : -1);
            }
        }
        return answers;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
