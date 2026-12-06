#!/usr/bin/env bash
# Commit everything, tag the first version, push to GitHub, and print the text for the LMS.
# First time: creates a PRIVATE GitHub repo with the GitHub CLI (it asks you to log in once).
#   bash scripts/finalize.sh
set -euo pipefail
cd "$(dirname "$0")/.."
TAG=${TAG:-v1-first-version}
REPO_NAME=${REPO_NAME:-ee599-rtl-debug-agent}

if grep -rq --exclude-dir=.venv --exclude-dir=.git "sk-[A-Za-z0-9_-]\{20,\}" --include="*.py" --include="*.md" --include="*.json" --include="*.sh" . 2>/dev/null; then
  echo "STOP: something that looks like an API key is in a tracked file. Remove it first."; exit 1
fi

[ -d .git ] || git init -q -b main

if ! git remote get-url origin >/dev/null 2>&1; then
  if ! gh auth status >/dev/null 2>&1; then
    echo "==> Log in to GitHub (a browser window opens)"; gh auth login --web --git-protocol https
  fi
  echo "==> Creating private GitHub repo $REPO_NAME"
  gh repo create "$REPO_NAME" --private --source=. --remote=origin
fi

echo "==> Rebuilding the submission PDFs with the repository link"
PY=.venv/bin/python; [ -x "$PY" ] || PY=python3
$PY scripts/build_submission.py || true

git add -A
git -c user.name="${GIT_NAME:-Om Prajapati}" -c user.email="${GIT_EMAIL:-$(git config user.email)}" \
    commit -q -m "First version submission: application, 23 cases, evaluation results, docs" || echo "(nothing new to commit)"
git tag -f "$TAG" >/dev/null
git push -u origin HEAD
git push -f origin "$TAG"

URL=$(git remote get-url origin | sed -e 's#^git@github.com:#https://github.com/#' -e 's#\.git$##')
HASH=$(git rev-parse HEAD)
cat <<TXT

================ Paste into the LMS ================
Repository: $URL
Commit hash: $HASH
Git tag: $TAG  ($URL/tree/$TAG)
Attached: submission/1_Project_Plan.pdf (one-page plan), submission/2_Supporting_Materials.pdf
(cases + PASS/FAIL rules, evaluation results + baseline comparison, architecture diagram,
setup and evaluation instructions, analysis of two failed cases, improvement plan).
====================================================
The repo is PRIVATE: add your instructor as a collaborator so they can see it:
  GitHub website > your repo > Settings > Collaborators > Add people
  (or: gh api -X PUT repos/OWNER/$REPO_NAME/collaborators/INSTRUCTOR_USERNAME)
TXT
