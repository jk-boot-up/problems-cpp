#include "../src/duplicate_folders.hpp"

#include <iterator>
#include <set>
#include <string>
#include <vector>

#include "../src/string_utils.hpp"
#include "check.hpp"

static std::set<std::vector<std::string>> kept(const std::vector<std::string>& paths) {
    std::vector<std::vector<std::string>> in;
    for (const std::string& p : paths) in.push_back(split(p, '/'));
    return asSet(DuplicateFolders().deleteDuplicateFolder(in));
}

TEST(examples) {
    expectEqual(std::set<std::vector<std::string>>{{"d"}, {"d", "a"}}, kept({"a", "c", "d", "a/b", "c/b", "d/a"}));
    expectEqual(std::set<std::vector<std::string>>{{"c"}, {"c", "b"}, {"a"}, {"a", "b"}},
                kept({"a", "c", "a/b", "c/b", "a/b/x", "a/b/x/y", "w", "w/y"}));
    expectEqual(4, std::ssize(kept({"a/b", "c/d", "c", "a"})));
}
