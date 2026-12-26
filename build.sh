#!/usr/bin/env bash
set -e

echo "Atualizando versão via Git Tags..."
VERSAO=$(python3 -m setuptools_scm)

if [ -z "$VERSAO" ]; then
    echo "Erro: Não foi possível obter a versão."
    exit 1
fi

echo "=========================================="
echo "Versão detectada: $VERSAO"
echo "=========================================="
echo ""
echo "Escolha o alvo da compilação:"
echo "[1] Desktop (Linux)"
echo "[2] Sair"
read -p "Digite o número e pressione Enter: " OPCAO

build_desktop() {
    echo ""
    echo "Compilando Desktop: ControleFinanceiro-${VERSAO}..."
    pyinstaller --noconfirm --onefile --windowed \
    --name "ControleFinanceiro-$VERSAO" \
    --icon "assets/icone.png" \
    --add-data "assets:assets" \
    --add-data "src/.env:src" \
    main.py
}

sair(){
    echo " "
}

case $OPCAO in
    1) build_desktop ;;
    2) sair;;
    *) echo "Opção inválida."; exit 1 ;;
esac

echo ""
echo "=========================================="
echo "Processo finalizado!"
echo "=========================================="
