"""Probe only, on PYTHONPATH of the scenario's surface world: time each watcher's link to its
board, and, with PROBE_WELCOME_DELAY, hold the first `demo` watcher's `welcome` that long."""

import os
import sys
import time

LOG = os.environ.get("PROBE_LOG")
ARGV = list(getattr(sys, "orig_argv", []))

if LOG and "watch" in ARGV and "chantier" in ARGV and "--once" not in ARGV:
    from chantier.clients.tui import link
    from chantier.forge import watch

    def say(text):
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%H:%M:%S')} watcher {os.getpid()} {text}\n")

    take, silent = watch.Watch._take, watch.Watch._silent

    def timed_take(self, item, now):
        if isinstance(item, link.Linked):
            waited = None if self.unlinked_since is None else round(now - self.unlinked_since, 2)
            say(f"{self.project}: Linked transport={item.transport} after={waited} s")
        return take(self, item, now)

    def told_silent(self):
        say(f"{self.project}: SILENT end (limit {watch.SILENT_S} s)")
        return silent(self)

    watch.Watch._take, watch.Watch._silent = timed_take, told_silent

    delay = float(os.environ.get("PROBE_WELCOME_DELAY", "0"))
    if delay and "demo" in ARGV[-6:] and "--after" not in ARGV:
        try:
            os.close(os.open(LOG + ".delayed", os.O_CREAT | os.O_EXCL))
        except FileExistsError:
            pass
        else:
            # give up sooner: in the red run the watcher had ended before the next `status`
            watch.SILENT_S = float(os.environ.get("PROBE_SILENT_S", watch.SILENT_S))
            opened = link.Link._open

            def late_open(self):
                welcome = opened(self)
                say(f"holding the welcome {delay} s")
                time.sleep(delay)
                return welcome

            link.Link._open = late_open
