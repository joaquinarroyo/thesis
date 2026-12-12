#!/usr/bin/env bash
# Gets the machine ready to compile the document.
#
# All that is needed is tectonic: a single binary that downloads the LaTeX
# packages the document asks for, instead of demanding a full multi-GB TeX Live
# of which this document uses a fraction.
#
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

# ── Compile, which is the only proof it works ───────────────────────────────
# No --outdir: the versioned PDF lives beside its sources, in paper/, which is
# where tectonic leaves it. Writing it anywhere else leaves a second copy that
# goes stale silently, and one did.
#
# Twice, the first run keeping the auxiliary files: without a main.aux from an
# earlier run, tectonic 0.15.0 misplaces a subscript in the figure of the
# overlapping buckets. AGENTS.md has the details.
echo ""
echo "compiling ..."
cd "$REPO_DIR/paper"
if tectonic --keep-intermediates main.tex >/dev/null 2>&1 \
    && tectonic main.tex >/dev/null 2>&1; then
    echo "done: $REPO_DIR/paper/main.pdf"
else
    echo "error: tectonic is installed but the compile failed."
    echo "       Run this to see why:"
    echo "         cd paper && tectonic --keep-intermediates main.tex && tectonic main.tex"
    exit 1
fi
