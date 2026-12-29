# make test                     tests every project, several at a time (JOBS=n sets how many)
# make test ONLY='0001-* 0015-*'  tests only these problems
# make clean                    removes all build output
JOBS ?= $(shell getconf _NPROCESSORS_ONLN 2>/dev/null || echo 4)
ONLY ?= *

.PHONY: test clean
test:
	@python3 tools/test_all.py --jobs $(JOBS) $(ONLY:%='%')

clean:
	@rm -rf [0-9]*/v*/build
