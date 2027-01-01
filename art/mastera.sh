#!/bin/zsh
# ART-35: zsh art/mastera.sh lo|hi — восемнадцать мастеров, по три на билет (lo — проба с новым воротом, hi — чистовые, готовые не повторяются)
A=${0:a:h}; export SCR=masters.py
for g in "m_xanende_1 m_xanende_2 m_xanende_3" "m_asiq_1 m_asiq_2 m_asiq_3" "m_xettat_1 m_xettat_2 m_xettat_3" "m_dervis_1 m_dervis_2 m_dervis_3" "m_axund_1 m_axund_2 m_axund_3" "m_alim_1 m_alim_2 m_alim_3"; do zsh $A/ryad.sh ${1:-lo} ${=g}; done
