#!/usr/bin/env bash
# docs/산출물/ 하위 .md 파일을 PDF로 변환한다.
# 의존: pandoc, texlive-xetex (또는 wkhtmltopdf fallback)
# 사용: bash scripts/build_docs.sh [--changed-only]
#
# CHANGED_ONLY=1 이면 git diff --name-only 로 변경된 .md 파일만 변환.

set -uo pipefail

CHANGED_ONLY="${1:-}"
DELIVERABLE_DIR="docs/산출물"
LOG_FILE="docs/산출물/.build.log"

mkdir -p "$DELIVERABLE_DIR"
echo "=== build_docs $(date -u +%Y-%m-%dT%H:%M:%SZ) ===" > "$LOG_FILE"

# 변환 대상 목록 결정
if [[ "$CHANGED_ONLY" == "--changed-only" ]]; then
    mapfile -t TARGETS < <(git diff --name-only HEAD~1 HEAD 2>/dev/null | grep "^$DELIVERABLE_DIR/.*\.md$" || true)
else
    mapfile -t TARGETS < <(find "$DELIVERABLE_DIR" -name "*.md" | sort)
fi

if [[ ${#TARGETS[@]} -eq 0 ]]; then
    echo "No .md files to convert." | tee -a "$LOG_FILE"
    exit 0
fi

PASS=0
FAIL=0

# 로컬 override: export ANDF_CJK_FONT="맑은 고딕"
# CI: 미설정 → Noto Serif CJK KR (apt에서 설치됨)
CJK_FONT="${ANDF_CJK_FONT:-Noto Serif CJK KR}"

for md in "${TARGETS[@]}"; do
    [[ -f "$md" ]] || continue
    # README.md는 CI 안내 파일 — PDF 변환 제외
    [[ "$(basename "$md")" == "README.md" ]] && continue
    # 감사리포트·변경사유서는 docs/agents/ 위치여야 함 — docs/산출물/에 있으면 오염
    if echo "$md" | grep -qE "감사리포트|변경사유서"; then
        echo "WARN: $md 는 docs/agents/ 위치여야 함 — skip" | tee -a "$LOG_FILE"
        FAIL=$((FAIL+1))
        continue
    fi
    pdf="${md%.md}.pdf"
    echo -n "Converting $md → $pdf ... "

    if pandoc "$md" \
        --pdf-engine=xelatex \
        -V geometry:margin=2cm \
        -V mainfont="$CJK_FONT" \
        -V CJKmainfont="$CJK_FONT" \
        -V fontsize=11pt \
        --toc \
        -o "$pdf" 2>>"$LOG_FILE"; then
        echo "OK"
        echo "OK: $pdf" >> "$LOG_FILE"
        PASS=$((PASS+1))
    else
        echo "FAIL"
        echo "FAIL: $md" >> "$LOG_FILE"
        FAIL=$((FAIL+1))
    fi
done

echo ""
echo "Done: ${PASS} OK, ${FAIL} FAIL" | tee -a "$LOG_FILE"
[[ $FAIL -eq 0 ]]
