#!/usr/bin/env bash
# Deja la máquina en condiciones de compilar el documento.
#
# Lo único que hace falta es tectonic: un binario suelto que se baja los
# paquetes LaTeX que el documento pide, en vez de exigir una TeX Live completa
# de varios GB de la que este documento usa una fracción.
#
# Soporta Linux y macOS, que son los dos sistemas donde se trabaja esto.
# Windows no está soportado: el script se planta antes de hacer nada.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

case "$(uname -s)" in
    Darwin) OS=macos ;;
    Linux)  OS=linux ;;
    *)
        echo "❌ Sistema no soportado: $(uname -s)"
        echo "   Este repo se compila en Linux y macOS únicamente."
        exit 1
        ;;
esac

echo "🖥️  $OS"

# ── tectonic ─────────────────────────────────────────────────────────────────
# El chequeo va antes que cualquier instalación: correr esto sobre una máquina
# que ya lo tiene es lo normal (después de un clone nuevo, o por costumbre), y
# no tiene que reinstalar nada ni pedir sudo por las dudas.
if command -v tectonic &>/dev/null; then
    echo "✅ tectonic ya instalado: $(command -v tectonic) ($(tectonic --version 2>&1 | head -1))"
else
    echo "📦 Instalando tectonic ..."
    if [ "$OS" = macos ]; then
        if ! command -v brew &>/dev/null; then
            echo "❌ Falta Homebrew. Instalalo desde https://brew.sh y volvé a correr esto."
            exit 1
        fi
        brew install tectonic
    else
        # El instalador oficial deja el binario en el directorio actual, no en
        # el PATH. Se corre en un temporal y se mueve a ~/.local/bin, que es lo
        # que espera un usuario sin sudo.
        INSTALL_DIR="$HOME/.local/bin"
        mkdir -p "$INSTALL_DIR"
        TMP="$(mktemp -d)"
        trap 'rm -rf "$TMP"' EXIT
        (cd "$TMP" && curl -fsSL https://drop-sh.fullyjustified.net | sh)
        mv "$TMP/tectonic" "$INSTALL_DIR/tectonic"
        chmod +x "$INSTALL_DIR/tectonic"
        echo "✅ tectonic instalado en $INSTALL_DIR"
        case ":$PATH:" in
            *":$INSTALL_DIR:"*) ;;
            *)
                echo "⚠️  $INSTALL_DIR no está en tu PATH. Agregá a tu shell rc:"
                echo "     export PATH=\"\$HOME/.local/bin:\$PATH\""
                export PATH="$INSTALL_DIR:$PATH"
                ;;
        esac
    fi
fi

# ── Compilar, que es la única prueba de que sirve ────────────────────────────
# --outdir .. no es cosmético: el PDF versionado vive en la raíz del repo. Sin
# eso queda una segunda copia en src/ que se desactualiza en silencio.
echo ""
echo "📄 Compilando el documento ..."
cd "$REPO_DIR/src"
if tectonic -X compile main.tex --outdir .. >/dev/null 2>&1; then
    echo "✅ Compila: $REPO_DIR/main.pdf"
else
    echo "⚠️  tectonic está instalado pero la compilación falló."
    echo "   Corré esto para ver por qué:"
    echo "     cd src && tectonic -X compile main.tex --outdir .."
    exit 1
fi
