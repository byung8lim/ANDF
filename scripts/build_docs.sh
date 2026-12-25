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

for md in "${TARGETS[@]}"; do
    [[ -f "$md" ]] || continue
    pdf="${md%.md}.pdf"
    echo -n "Converting $md → $pdf ... "

    if pandoc "$md" \
        --pdf-engine=xelatex \
        -V geometry:margin=2cm \
        -V mainfont="Noto Serif CJK KR" \
        -V CJKmainfont="Noto Serif CJK KR" \
        -V fontsize=11pt \
        --toc \
        -o "$pdf" 2>>"$LOG_FILE"; then
        echo "OK"
        echo "OK: $pdf" >> "$LOG_FILE"
        PASS=$((PASS+1))
    else
        echo "FAIL (xelatex) — trying wkhtmltopdf fallback"
        # fallback: pandoc → html → wkhtmltopdf
        html="${md%.md}.html"
        if pandoc "$md" -o "$html" 2>>"$LOG_FILE" && \
           wkhtmltopdf --encoding utf-8 "$html" "$pdf" 2>>"$LOG_FILE"; then
            rm -f "$html"
            echo "OK (fallback)"
            echo "OK-fallback: $pdf" >> "$LOG_FILE"
            PASS=$((PASS+1))
        else
            rm -f "$html"
            echo "FAIL"
            echo "FAIL: $md" >> "$LOG_FILE"
            FAIL=$((FAIL+1))
        fi
    fi
done

echo ""
echo "Done: ${PASS} OK, ${FAIL} FAIL" | tee -a "$LOG_FILE"
[[ $FAIL -eq 0 ]]
