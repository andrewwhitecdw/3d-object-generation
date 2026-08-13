import os
import subprocess
import sys
import time
import unittest

import psutil

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from terminator import TrellisTerminator


class TestTrellisTerminator(unittest.TestCase):
    def test_terminate_process_kills_running_subprocess(self):
        """terminate_process should stop a real child process on all platforms."""
        proc = subprocess.Popen(
            [sys.executable, "-c", "import time; time.sleep(3600)"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        self.addCleanup(self._kill_if_alive, proc)

        # Give the OS a moment to register the process
        time.sleep(0.5)
        self.assertTrue(psutil.pid_exists(proc.pid))

        terminator = TrellisTerminator()
        result = terminator.terminate_process(proc.pid)

        self.assertTrue(result, "terminate_process should report success")
        self.assertFalse(
            psutil.pid_exists(proc.pid),
            "process should no longer exist after termination",
        )

        # Avoid ResourceWarning if pipes are still open
        proc.wait(timeout=5)

    def _kill_if_alive(self, proc):
        try:
            if proc.poll() is None:
                proc.kill()
                proc.wait(timeout=5)
        except Exception:
            pass

