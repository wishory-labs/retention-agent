#!/usr/bin/env bash
# =============================================================
#  PUSH.sh — RetentionAgent 초기 GitHub 푸시 스크립트
#  사용: Luke 로컬 터미널에서 `bash PUSH.sh` 실행
#  전제:
#    1) GitHub 에 wishory-labs organization 이 생성되어 있어야 함
#    2) wishory-labs/retention-agent (Public) 리포가 **Empty** 로 생성되어 있어야 함
#       (README, license, gitignore 없이 완전 비어있는 상태)
#    3) 로컬에 git + gh (선택) 설치
# =============================================================
set -euo pipefail

REPO_URL="https://github.com/wishory-labs/retention-agent.git"

echo "🔍 .env 파일이 실수로 커밋될 위험 있는지 사전 체크..."
if [[ -f .env ]]; then
  if ! git check-ignore -q .env 2>/dev/null; then
    echo "⚠️  .env 가 .gitignore 에 적용되지 않고 있습니다. 중단합니다."
    exit 1
  fi
fi
echo "✅ .env 보호 확인 완료"

echo ""
echo "📦 Git 초기화"
git init
git branch -M main

echo ""
echo "📋 스테이징 (선택적: .env 와 venv 는 .gitignore 로 제외됨)"
git add .
git status

echo ""
echo "💬 초기 커밋"
git commit -m "feat: initial RetentionAgent scaffold with 20 synthetic candidates

- 4-agent pipeline scaffold (signal_extraction, ras_scoring, retention_predictor, explainer)
- Streamlit UI with Nemotron NIM integration (ui/app.py)
- 20 synthetic Korean manufacturing candidate profiles
- Day 0 checklist (docs/DAY0_CHECKLIST.md)
- NIM smoke test (test_nim.py)
"

echo ""
echo "🔗 원격 연결: $REPO_URL"
git remote add origin "$REPO_URL" 2>/dev/null || git remote set-url origin "$REPO_URL"

echo ""
echo "🚀 Push → main"
git push -u origin main

echo ""
echo "🎉 완료. https://github.com/wishory-labs/retention-agent 에서 확인하세요."
