#!/usr/bin/env bash
# Installs what working on the thesis needs, and nothing else:
#
# - tectonic, to compile the document: a single binary that downloads the LaTeX
#   packages the document asks for, instead of a full multi-GB TeX Live.
# - uv, and with it the environment of the code in src/ (`uv sync`).
#
# It does not compile: `cd document && tectonic -X compile main.tex` does.
# Supports Linux and macOS, the two systems this is worked on. Windows is not
# supported: the script stops before doing anything.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

case "$(uname -s)" in
    Darwin) OS=macos ;;
    Linux)  OS=linux ;;
    *)
        echo "error: unsupported system: $(uname -s)"
        echo "       This repo compiles on Linux and macOS only."
        exit 1
        ;;
esac

echo "system: $OS"

# ── tectonic ─────────────────────────────────────────────────────────────────
# The check comes before any install: running this on a machine that already
# has it is the normal case (after a fresh clone, or out of habit), and it must
# not reinstall anything or ask for sudo just in case.
if command -v tectonic &>/dev/null; then
    echo "tectonic: already installed at $(command -v tectonic)"
else
    echo "tectonic: installing ..."
    if [ "$OS" = macos ]; then
        if ! command -v brew &>/dev/null; then
            echo "error: Homebrew is missing. Install it from https://brew.sh and run this again."
            exit 1
        fi
        brew install tectonic
    else
        # The official installer drops the binary in the current directory,
        # not on PATH. It is run in a temp dir and moved to ~/.local/bin, which
        # is what a user without sudo expects.
        INSTALL_DIR="$HOME/.local/bin"
        mkdir -p "$INSTALL_DIR"
        TMP="$(mktemp -d)"
        trap 'rm -rf "$TMP"' EXIT
        (cd "$TMP" && curl -fsSL https://drop-sh.fullyjustified.net | sh)
        mv "$TMP/tectonic" "$INSTALL_DIR/tectonic"
        chmod +x "$INSTALL_DIR/tectonic"
        echo "tectonic: installed at $INSTALL_DIR"
        case ":$PATH:" in
            *":$INSTALL_DIR:"*) ;;
            *)
                echo "warning: $INSTALL_DIR is not on your PATH. Add to your shell rc:"
                echo "         export PATH=\"\$HOME/.local/bin:\$PATH\""
                export PATH="$INSTALL_DIR:$PATH"
                ;;
        esac
    fi
fi

# ── uv and the code's environment ───────────────────────────────────────────
if command -v uv &>/dev/null; then
    echo "uv: already installed at $(command -v uv)"
else
    echo "uv: installing ..."
    if [ "$OS" = macos ] && command -v brew &>/dev/null; then
        brew install uv
    else
        curl -LsSf https://astral.sh/uv/install.sh | sh
        export PATH="$HOME/.local/bin:$PATH"
    fi
fi

echo ""
echo "src/: uv sync ..."
cd "$REPO_DIR/src"
uv sync
echo ""
echo "done. Next:"
echo "  cd document && tectonic -X compile main.tex   # the document"
echo "  cd src && uv run gen check                    # the figures and tables"
