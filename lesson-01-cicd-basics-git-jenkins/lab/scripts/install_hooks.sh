#!/bin/sh
# Installs Lesson 1 sample Git hooks into .git/hooks/

set -e

REPO_ROOT="$(git rev-parse --show-toplevel)"
HOOKS_SRC="$REPO_ROOT/lesson-01-cicd-basics-git-jenkins/lab/hooks"
HOOKS_DST="$REPO_ROOT/.git/hooks"

for hook in pre-commit commit-msg; do
    if [ -f "$HOOKS_DST/$hook" ] && [ ! -f "$HOOKS_DST/$hook.bak" ]; then
        cp "$HOOKS_DST/$hook" "$HOOKS_DST/$hook.bak"
        echo "Backed up existing $hook -> $hook.bak"
    fi
    cp "$HOOKS_SRC/$hook" "$HOOKS_DST/$hook"
    chmod +x "$HOOKS_DST/$hook"
    echo "Installed Git hook: $HOOKS_DST/$hook"
done

echo ""
echo "Done! Next time you run 'git commit', both hooks will run automatically."
echo "To uninstall later, run:"
echo "  rm \"$HOOKS_DST/pre-commit\" \"$HOOKS_DST/commit-msg\""
