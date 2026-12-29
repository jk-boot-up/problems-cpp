#include "../src/remove_sub_folders.hpp"

#include <algorithm>
#include <string>
#include <vector>

#include "check.hpp"

static RemoveSubFolders solution;

static std::vector<std::string> solve(const std::vector<std::string>& f) {
    std::vector<std::string> out = solution.removeSubfolders(f);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({"/a", "/c/d", "/c/f"}, solve({"/a", "/a/b", "/c/d", "/c/d/e", "/c/f"}));
    expectEqual({"/a"}, solve({"/a", "/a/b/c", "/a/b/d"}));
    expectEqual({"/a/b/c", "/a/b/ca", "/a/b/d"}, solve({"/a/b/c", "/a/b/ca", "/a/b/d"}));
}
