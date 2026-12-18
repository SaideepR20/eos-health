"""SCRATCH PROBE (never part of a PR): exit code of each simulation script."""
import subprocess, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ["simulation/ecg/ecg_frontend_sim.py", "simulation/ppg-spo2/ppg_biosensor_sim.py",
           "simulation/power/power_budget_sim.py", "simulation/signal-integrity/signal_integrity_sim.py"]
@pytest.mark.parametrize("script", SCRIPTS)
def test_probe_script_exit_code(script):
    r = subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT, capture_output=True, text=True)
    fails = [l for l in r.stdout.splitlines() if "FAIL" in l]
    assert r.returncode == 0, f"exit {r.returncode}; FAIL lines: {fails}"
def test_probe_ppg_hba1c_check_rate():
    sys.path.insert(0, str(ROOT / "simulation/ppg-spo2"))
    import numpy as np, ppg_biosensor_sim as s
    np.random.seed(7); lv = [5.0, 5.7, 6.5, 8.0, 10.0]; bad = 0
    for _ in range(300):
        bad += np.mean([abs(s.simulate_5wavelength_hba1c(h)[0] - h) for h in lv]) >= 0.5
    assert bad == 0, f"PROBE: HbA1c check failed in {bad}/300 runs"
