#include "../src/duplicate_files.hpp"

#include <set>
#include <string>
#include <vector>

#include "check.hpp"

static DuplicateFiles solution;

static std::set<std::set<std::string>> solve(const std::vector<std::string>& paths) {
    std::set<std::set<std::string>> out;
    for (const std::vector<std::string>& group : solution.findDuplicate(paths)) out.insert(asSet(group));
    return out;
}

TEST(examples) {
    expectEqual(
        {{"root/4.txt", "root/a/2.txt", "root/c/d/4.txt"}, {"root/a/1.txt", "root/c/3.txt"}},
        solve({"root/a 1.txt(abcd) 2.txt(efgh)", "root/c 3.txt(abcd)", "root/c/d 4.txt(efgh)", "root 4.txt(efgh)"}));
    expectEqual({}, solve({"root/a 1.txt(x)", "root/b 1.txt(y)"}));
}
