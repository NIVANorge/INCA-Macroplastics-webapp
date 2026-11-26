#!/bin/bash
cd "$HOME/INCA-Macro-Local/docs" || exit 1
source "$HOME/INCA-Macro-Local/.venv/bin/activate"

echo "=========================================="
echo " Starting INCA-Macroplastics locally"
echo "=========================================="
echo
echo "When startup finishes, open the Local URL"
echo "shown below in your Windows browser."
echo

exec streamlit run INCA_Macro_WSL.py
