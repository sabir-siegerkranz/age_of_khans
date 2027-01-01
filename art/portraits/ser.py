"""Серая проба любого портрета лучами, без рендера и очереди: ser.py praviteli r_kar r_qub … -> ws/out/<id>_ser.png. Видно лицо, шапку, ворот; волос нет."""
import sys, importlib, hashlib, khan
from deti import seraya
from mh import WS
mod = importlib.import_module(sys.argv[1])
for pid in sys.argv[2:]:
    C = mod.spec_of(pid); C = C[0] if isinstance(C, tuple) else C
    seraya(khan.Man(C, int(hashlib.md5(pid.encode()).hexdigest()[:6], 16)).build(), f'{WS}/out/{pid}_ser.png'); print('СЕРАЯ', pid, flush=True)
