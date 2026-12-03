# ============================================================
# BLOQUE 1. CONFIGURACION GENERAL
# ============================================================

import os
import numpy as np
import torch

print("=" * 65)
print("SISTEMA INTELIGENTE DE LOGISTICA")
print("LOGISTICA MEXICANA S.A. DE C.V.")
print("=" * 65)

np.random.seed(42)
torch.manual_seed(42)

TOTAL_ENVIOS = 1_000_000

os.makedirs("datos", exist_ok=True)
os.makedirs("modelos", exist_ok=True)
os.makedirs("resultados", exist_ok=True)

# El alumno puede cambiar este valor.
# False permite trabajar primero con las actividades 1, 2 y 3.

EJECUTAR_CNN = True