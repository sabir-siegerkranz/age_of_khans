"""сторож памяти: меряет всю память процесса вместе со сжатой и ушедшей на диск, пишет пик в журнал; больше предела (PAMYAT, ГБ, обычно 5) — останавливает себя"""
import ctypes, os, threading, time, atexit
_lib = ctypes.CDLL('/usr/lib/libproc.dylib'); _pik = [0., 0.]
def seychas():
    b = (ctypes.c_uint64 * 64)(); return b[9] / 2 ** 30 if _lib.proc_pid_rusage(os.getpid(), 0, ctypes.byref(b)) == 0 else 0.   # rusage_info_v0: uuid — два слова, phys_footprint — десятое
def _sledit():
    top = float(os.environ.get('PAMYAT', 5))
    while True:
        g = seychas(); _pik[0] = max(_pik[0], g)
        if g > top: print('ПАМЯТЬ больше предела: %.1f ГБ, остановлен' % g, flush=True); os._exit(9)
        if _pik[0] > _pik[1] + .25: _pik[1] = _pik[0]; print('ПАМЯТЬ %.1f ГБ' % _pik[0], flush=True)
        time.sleep(.5)
threading.Thread(target=_sledit, daemon=True).start(); atexit.register(lambda: print('ПАМЯТЬ пик %.1f ГБ' % _pik[0], flush=True))
