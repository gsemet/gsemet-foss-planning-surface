import signal, sys
from okf_schema.okfreq import move
from okf_schema.okfreq.cli import okfreq
step, name = sys.argv.pop(1), sys.argv.pop(1)
original = getattr(move, name)
def patched(*args):
    original(*args)
    if step == "-" or args[0] == step:
        signal.raise_signal(signal.SIGINT)
setattr(move, name, patched)
okfreq()
