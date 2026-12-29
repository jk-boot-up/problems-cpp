#pragma once

#include <iterator>
#include <string>
#include <utility>
#include <vector>

#include "my_hash_map.hpp"

class EvaluateDivision {
    MyHashMap<std::string, std::string> parent;
    MyHashMap<std::string, double> weight;  // x / parent(x)

    std::string find(const std::string& x) {
        std::string p = parent.at(x);
        if (p != x) {
            std::string root = find(p);
            weight[x] = weight.at(x) * weight.at(p);
            parent[x] = std::move(root);
        }
        return parent.at(x);
    }

public:
    std::vector<double> calcEquation(const std::vector<std::vector<std::string>>& equations,
                                     const std::vector<double>& values,
                                     const std::vector<std::vector<std::string>>& queries) {
        for (int i = 0; i < std::ssize(values); ++i) {
            const std::string& a = equations[i][0];
            const std::string& b = equations[i][1];
            for (const std::string& v : std::vector<std::string>{a, b}) {
                if (!parent.contains(v)) {
                    parent[v] = v;
                    weight[v] = 1.0;
                }
            }
            std::string ra = find(a);
            std::string rb = find(b);
            if (ra != rb) {
                parent[ra] = rb;
                weight[ra] = values[i] * weight.at(b) / weight.at(a);
            }
        }
        std::vector<double> out(queries.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            const std::string& c = queries[i][0];
            const std::string& d = queries[i][1];
            if (!parent.contains(c) || !parent.contains(d) || find(c) != find(d)) out[i] = -1.0;
            else out[i] = weight.at(c) / weight.at(d);
        }
        return out;
    }
};
