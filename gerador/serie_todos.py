# Junta todos os lotes da série. Ao criar um lote novo, acrescente o nome dele em LOTES.
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LOTES = ["serie_lote1", "serie_lote2", "serie_lote3", "serie_lote4", "serie_lote5", "serie_lote6", "serie_lote7"]
DIAS = {}
for _n in LOTES:
    DIAS.update(importlib.import_module(_n).DIAS)
CARROSSEIS = [c for v in DIAS.values() for c in v]
