#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class EvaluateDivision {
    using Graph = MyHashMap<std::string, MyHashMap<std::string, double>>;

public:
    std::vector<double> calcEquation(const std::vector<std::vector<std::string>>& equations,
                                     const std::vector<double>& values,
                                     const std::vector<std::vector<std::string>>& queries) {
        Graph graph;
        for (int i = 0; i < std::ssize(values); ++i) {
            const std::string &a = equations[i][0], &b = equations[i][1];
            graph[a][b] = values[i];
            graph[b][a] = 1.0 / values[i];
        }
        std::vector<double> out;
        for (const std::vector<std::string>& q : queries) {
            MyHashSet<std::string> seen;
            bool known = graph.contains(q[0]) && graph.contains(q[1]);
            out.push_back(known ? dfs(graph, q[0], q[1], seen) : -1.0);
        }
        return out;
    }

private:
    double dfs(const Graph& graph, const std::string& cur, const std::string& target, MyHashSet<std::string>& seen) {
        if (cur == target) return 1.0;
        seen.insert(cur);
        for (const auto& e : graph.at(cur)) {
            if (seen.contains(e.key)) continue;
            double rest = dfs(graph, e.key, target, seen);
            if (rest >= 0) return e.value * rest;
        }
        return -1.0;
    }
};
