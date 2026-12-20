#!/usr/bin/env bash
# One-time setup for Resemble Enhance (used by `narrate --release`).
#
# Creates its own venv (resemble-enhance pins torch 2.1.1, which needs
# Python 3.10 or 3.11), installs the CPU build of torch, installs
# resemble-enhance, and downloads the model from Hugging Face.
#
# Usage:
#   tools/narrate/scripts/setup_enhance.sh [VENV_DIR] [MODEL_DIR]
# Defaults:
#   VENV_DIR  = ~/.venvs/resemble-enhance
#   MODEL_DIR = ~/.cache/narrate/resemble-enhance   (the Hugging Face repo clone)
#
# Needs: git, git-lfs, and either uv or python3.11 / python3.10.
set -euo pipefail

VENV="${1:-$HOME/.venvs/resemble-enhance}"
MODEL_REPO="${2:-$HOME/.cache/narrate/resemble-enhance}"
TORCH_INDEX="https://download.pytorch.org/whl/cpu"

say() { printf '\n== %s\n' "$*"; }

# 1. Python + venv -----------------------------------------------------------
if [ ! -x "$VENV/bin/python" ]; then
  say "Creating venv at $VENV"
  if command -v uv >/dev/null 2>&1; then
    uv venv --python 3.11 "$VENV"
  else
    PY=""
    for cand in python3.11 python3.10; do
      if command -v "$cand" >/dev/null 2>&1; then PY="$cand"; break; fi
    done
    if [ -z "$PY" ]; then
      echo "Need Python 3.10 or 3.11 (torch 2.1.1 does not support newer)." >&2
      echo "Install uv (https://docs.astral.sh/uv/) or python3.11, then re-run." >&2
      exit 1
    fi
    "$PY" -m venv "$VENV"
  fi
fi
PYBIN="$VENV/bin/python"

if command -v uv >/dev/null 2>&1; then
  PIP=(uv pip install --python "$PYBIN")
else
  "$PYBIN" -m pip install -q --upgrade pip
  PIP=("$PYBIN" -m pip install)
fi

# 2. torch (CPU build: much smaller than the default CUDA wheels) -----------
say "Installing torch 2.1.1 (CPU)"
"${PIP[@]}" --index-url "$TORCH_INDEX" "torch==2.1.1" "torchaudio==2.1.1" "torchvision==0.16.1"

# 3. resemble-enhance --------------------------------------------------------
# DS_BUILD_OPS=0 stops deepspeed (a hard dependency) from compiling CUDA ops.
say "Installing resemble-enhance"
DS_BUILD_OPS=0 "${PIP[@]}" "resemble-enhance==0.0.1"

# 4. Model -------------------------------------------------------------------
say "Downloading the model to $MODEL_REPO"
if ! command -v git-lfs >/dev/null 2>&1 && ! git lfs version >/dev/null 2>&1; then
  echo "git-lfs is missing (e.g. sudo apt install git-lfs), then re-run." >&2
  exit 1
fi
mkdir -p "$(dirname "$MODEL_REPO")"
if [ -d "$MODEL_REPO/.git" ]; then
  GIT_LFS_SKIP_SMUDGE=1 git -C "$MODEL_REPO" pull --ff-only
else
  GIT_LFS_SKIP_SMUDGE=1 git clone https://huggingface.co/ResembleAI/resemble-enhance "$MODEL_REPO"
fi
git -C "$MODEL_REPO" lfs pull

MODEL="$MODEL_REPO/enhancer_stage2"
WEIGHTS="$MODEL/ds/G/default/mp_rank_00_model_states.pt"
if [ ! -s "$WEIGHTS" ] || [ "$(wc -c <"$WEIGHTS")" -lt 1000000 ]; then
  echo "Model weights missing or not downloaded by git-lfs: $WEIGHTS" >&2
  exit 1
fi

# 5. Smoke test --------------------------------------------------------------
say "Checking the install"
"$PYBIN" -c "import torch, resemble_enhance.enhancer.inference as m; print('torch', torch.__version__, 'OK')"

cat <<EOF

Done. Add these to your shell profile (~/.bashrc or ~/.zshrc):

  export NARRATE_ENHANCE_VENV="$VENV"
  export NARRATE_ENHANCE_MODEL="$MODEL"

Then check with:  narrate --check-enhance
EOF
