# nhud
Ultra-lightweight PC-to-phone live hardware telemetry monitor (FPS, CPU, GPU, RAM) built with a headless Python agent and a zero-bloat mobile dashboard/APK to preserve gaming performance.

# nHUD

**Zero-bloat PC-to-mobile hardware telemetry—monitor FPS, CPU, GPU, and RAM on Android over your local network without running heavy overlays or Python on your gaming PC.**

Built for players who want clean hardware visibility without extra screen clutter or background software eating into match performance. **nHUD** keeps the PC side lightweight and on-demand while handling charts, thermal alerts, and match logging on your phone.

---

## Key Features

* **Standalone PC Agent (`pc_agent.exe`):** Run on demand before a match and close when finished—no Python installation or permanent background service required.
* **Low-Overhead Telemetry:** Reads CPU and memory usage via `psutil`, NVIDIA GPU metrics directly through NVML, and live frame rates from RivaTuner (`RTSSSharedMemoryV2`) shared memory without rendering extra UI on the gaming rig.
* **Phone-First Match Dashboard:** View live FPS, frame time (`ms`), CPU/GPU/RAM bars, a real-time FPS sparkline, thermal warning flashes, and match session summaries (**Avg FPS**, **1% Low FPS**, **Peak GPU Temp**, and **Peak CPU Load**) on Android.
* **Simple Two-Part Release:** Ship a ready-to-run **PC `.zip`** alongside a standalone **Android `.apk`**.

---

## Releases

Download the latest release assets from the **Releases** tab:

* **`nHUD-PC-Agent.zip`** — Contains `pc_agent.exe` and quick setup instructions for Windows.
* **`nHUD.apk`** — Android app package for connecting to your PC over local Wi-Fi or USB tethering.

---

## Quick Start

### 1. Windows PC Setup
1. Download and extract **`nHUD-PC-Agent.zip`** from **Releases**.
2. Double-click **`pc_agent.exe`** to start the local telemetry server on port `8765` (allow Windows Defender Firewall for Private networks if prompted).
3. Run `ipconfig` in Command Prompt or PowerShell to find your PC's **IPv4 Address** (for example `192.168.1.24`).
4. *(Optional)* Keep RivaTuner Statistics Server (RTSS) open in the tray with its on-screen display disabled if you want live game FPS reported.
5. Close **`pc_agent.exe`** (`Ctrl + C` or close the window) once you finish gaming.

### 2. Android Phone Setup
1. Download and install **`nHUD.apk`** from **Releases**.
2. Connect your phone to the same router/network as your PC or use USB tethering.
3. Open **nHUD**, enter `<your-pc-ip>:8765` (for example `192.168.1.24:8765`), and tap **Connect**.
4. Choose **1s Fast** or **2s Eco** polling, or tap **Start Match Log** to record a session.

> **Connection Tip:** If Android blocks local `http://` traffic from an `https://` web/app context, enable **Insecure content** for your GitHub Pages origin in Chrome's **Site settings**, and make sure router client/AP isolation is turned off.

---

## Architecture

```text
[ Windows PC ]                                      [ Android Phone ]
pc_agent.exe (:8765) ─── Local JSON (LAN/Tether) ──► nHUD (APK / PWA)
  ├─ psutil (CPU & RAM)                              ├─ FPS & Frame Time Graph
  ├─ pynvml (GPU Temp, Load, VRAM)                   ├─ CPU / GPU / RAM Cards
  └─ RTSSSharedMemoryV2 (Live FPS)                   └─ Thermal Flash & Match Log
