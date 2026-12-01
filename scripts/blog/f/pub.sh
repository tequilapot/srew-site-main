#!/bin/bash
cd /workspace/srew-blog-f && python3 scripts/blog/f/patch.py && PUB_DATE=2026-12-02 python3 scripts/blog/publish.py "$@"
