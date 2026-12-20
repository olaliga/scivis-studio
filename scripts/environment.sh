# Shared by Bash entry points, from the repository root.
ANATOMY_REV=1482e8469b0a9e0d8cc18ea2740a01423d29ae80
PYTHON=${PYTHON:-python3}
if ! command -v "$PYTHON" >/dev/null && [[ "$PYTHON" == python3 ]]; then
  PYTHON=python
fi

check_python() {
  if ! command -v "$PYTHON" >/dev/null || ! "$PYTHON" -c 'import sys; sys.exit(sys.version_info < (3,9) or not __debug__)'; then
    echo "Need Python >=3.9 with assertions enabled. Set PYTHON and unset PYTHONOPTIMIZE. See INSTALL.md." >&2
    return 1
  fi
}

check_anatomy() {
  if [[ ! -e anatomy/.git ]] || [[ "$(git -C anatomy rev-parse HEAD)" != "$ANATOMY_REV" ]]; then
    echo "Expected Anatomy $ANATOMY_REV in anatomy/. Keep any local changes and see INSTALL.md." >&2
    return 1
  fi
  if ! git -C anatomy diff --quiet HEAD -- kit scripts examples/dial-indicator; then
    echo 'Anatomy sources differ from the pinned commit. Inspect git -C anatomy status.' >&2
    return 1
  fi
}
