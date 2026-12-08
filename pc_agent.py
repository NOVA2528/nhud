from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import mmap
import struct
import psutil

try:
    import pynvml
    pynvml.nvmlInit()
    GPU_HANDLE = pynvml.nvmlDeviceGetHandleByIndex(0)
    RAW_NAME = pynvml.nvmlDeviceGetName(GPU_HANDLE)
    GPU_NAME = RAW_NAME.decode("utf-8") if isinstance(RAW_NAME, bytes) else str(RAW_NAME)
except Exception:
    GPU_HANDLE = None
    GPU_NAME = "No NVML GPU"

# Prime psutil CPU counter once so subsequent calls return immediately without sleeping
psutil.cpu_percent(interval=None)


def read_rtss_fps() -> float:
    """Reads live game FPS directly from RivaTuner (RTSS) shared memory with zero hook overhead."""
    try:
        mm = mmap.mmap(-1, 4096, tagname="RTSSSharedMemoryV2", access=mmap.ACCESS_READ)
        sig, version, app_entry_size, app_arr_offset, app_arr_size, osd_entry_size, osd_arr_offset, osd_arr_size, osd_frame = struct.unpack_from("<4sIIIIIIII", mm, 0)
        if sig != b"RTSS":
            mm.close()
            return 0.0
        best_fps = 0.0
        for i in range(min(app_arr_size, 16)):
            offset = app_arr_offset + i * app_entry_size
            mm.seek(offset)
            chunk = mm.read(min(app_entry_size, 320))
            if len(chunk) >= 280:
                pid, name, flags, time0, time1, frames, frame_time = struct.unpack_from("<I260sIIIII", chunk, 0)
                if pid != 0 and frames > 0 and time1 > time0:
                    fps = (frames * 1000.0) / (time1 - time0)
                    if 1.0 <= fps <= 1000.0:
                        best_fps = max(best_fps, fps)
        mm.close()
        return round(best_fps, 1)
    except Exception:
        return 0.0


def collect_metrics() -> dict:
    cpu_pct = psutil.cpu_percent(interval=None)
    freq = psutil.cpu_freq()
    cpu_ghz = round(freq.current / 1000.0, 2) if freq else 0.0

    vm = psutil.virtual_memory()
    ram_used_gb = round((vm.total - vm.available) / (1024 ** 3), 1)
    ram_total_gb = round(vm.total / (1024 ** 3), 1)

    gpu_temp = None
    gpu_pct = None
    vram_used_mb = None
    vram_total_mb = None

    if GPU_HANDLE is not None:
        try:
            gpu_temp = pynvml.nvmlDeviceGetTemperature(GPU_HANDLE, pynvml.NVML_TEMPERATURE_GPU)
            util = pynvml.nvmlDeviceGetUtilizationRates(GPU_HANDLE)
            gpu_pct = util.gpu
            mem = pynvml.nvmlDeviceGetMemoryInfo(GPU_HANDLE)
            vram_used_mb = round(mem.used / (1024 ** 2))
            vram_total_mb = round(mem.total / (1024 ** 2))
        except Exception:
            pass

    return {
        "fps": read_rtss_fps(),
        "cpu_percent": cpu_pct,
        "cpu_ghz": cpu_ghz,
        "gpu_name": GPU_NAME,
        "gpu_temp": gpu_temp,
        "gpu_percent": gpu_pct,
        "vram_used_mb": vram_used_mb,
        "vram_total_mb": vram_total_mb,
        "ram_percent": vm.percent,
        "ram_used_gb": ram_used_gb,
        "ram_total_gb": ram_total_gb,
    }


class TelemetryHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/stats":
            payload = json.dumps(collect_metrics()).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8765), TelemetryHandler)
    print("nHUD PC Agent listening on port 8765 (Ctrl+C to stop)...")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
