# nhud
Ultra-lightweight PC-to-phone live hardware telemetry monitor (FPS, CPU, GPU, RAM) built with a headless Python agent and a zero-bloat mobile dashboard/APK to preserve gaming performance.

# nHUD

**Ultra-lightweight PC-to-phone live hardware telemetry monitor—built to watch your FPS, CPU, GPU, and RAM on Android without sacrificing gaming performance.**

Most hardware monitors either render heavy overlays on your gaming rig or spawn background processes that eat into CPU/GPU headroom. **nHUD** keeps your PC side minimal and headless while offloading all charts, alerts, and match logging to your phone.

---

## Why nHUD?

* **Zero PC UI Overhead:** All visual rendering, sparklines, and thermal flash alerts run on your phone—nothing is drawn on your gaming screen or rendered on your PC.
* **Low-Overhead Sensor Reads:** Reads CPU/RAM metrics via `psutil`, NVIDIA GPU stats directly through NVML (`nvidia-ml-py`) without spawning `nvidia-smi.exe` subprocesses, and live game frame rates from RivaTuner (`RTSSSharedMemoryV2`) shared memory.
* **On-Demand Execution:** Start the PC agent before a match over local Wi-Fi or USB tethering, and stop it cleanly with `Ctrl + C` when you are done.
* **Match Session Summaries:** Track **Average FPS**, **1% Low FPS**, **Peak GPU Temp**, and **Peak CPU Load** directly on your phone during a session.

---

## Downloads (Releases)

Grab the latest build from the **Releases** tab on this repository:

* **Android App (`.apk`):** Install **nHUD** directly on your Android phone.
* **PC Agent (`.zip`):** Extract and run the lightweight Python telemetry server on Windows.

---

## Quick Setup Guide

### 1. On Your Windows PC
1. Download and extract **`nHUD-PC-Agent.zip`** from **Releases** (or grab `pc_agent.py` from this repository).
2. Open PowerShell or Command Prompt in that folder and install the lightweight dependencies:
   ```bash
   pip install psutil nvidia-ml-py
