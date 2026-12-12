"""Transcribe audios del podcast con faster-whisper, con minutaje.

Uso:
    python herramientas/transcribir.py <audio o carpeta> <carpeta de salida> [--modelo small] [--cpu]

Escribe un .txt por audio con líneas "[mm:ss] texto". Si el .txt ya existe, lo salta.
Decodifica con ffmpeg (la versión instalada de PyAV choca con faster-whisper al abrir archivos).

GPU: usa CUDA si está disponible (requiere `pip install nvidia-cublas-cu12 "nvidia-cudnn-cu12==9.*"`);
si no, cae a CPU. Con 4 GB de VRAM caben hasta large-v3 en int8_float16.
"""
import argparse
import os
import subprocess
import sys


def _registrar_dlls_cuda():
    """En Windows, agrega al PATH de DLLs las bibliotecas CUDA instaladas por pip (paquetes nvidia-*)."""
    if sys.platform != "win32":
        return
    try:
        import nvidia
    except ImportError:
        return
    for base in nvidia.__path__:
        for sub in ("cublas", "cudnn"):
            bin_dir = os.path.join(base, sub, "bin")
            if os.path.isdir(bin_dir):
                os.add_dll_directory(bin_dir)
                os.environ["PATH"] = bin_dir + os.pathsep + os.environ["PATH"]


_registrar_dlls_cuda()

import numpy as np  # noqa: E402
from faster_whisper import WhisperModel  # noqa: E402

FFMPEG = os.environ.get("FFMPEG", "C:/Users/Usuario/Downloads/Utils/ffmpeg/ffmpeg")
EXTENSIONES = (".m4a", ".mp3", ".wav", ".flac", ".aac", ".ogg")


def cargar(ruta):
    crudo = subprocess.run(
        [FFMPEG, "-v", "error", "-i", ruta, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
        capture_output=True, check=True,
    ).stdout
    return np.frombuffer(crudo, np.float32)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("entrada")
    p.add_argument("salida")
    p.add_argument("--modelo", default="small")
    p.add_argument("--cpu", action="store_true", help="forzar CPU aunque haya GPU")
    a = p.parse_args()

    if os.path.isdir(a.entrada):
        audios = [os.path.join(a.entrada, f) for f in sorted(os.listdir(a.entrada)) if f.lower().endswith(EXTENSIONES)]
    else:
        audios = [a.entrada]
    os.makedirs(a.salida, exist_ok=True)

    modelo = None
    if not a.cpu:
        try:
            modelo = WhisperModel(a.modelo, device="cuda", compute_type="int8_float16")
            print("usando GPU (cuda)", flush=True)
        except Exception as e:  # sin GPU o sin DLLs: seguimos en CPU
            print(f"GPU no disponible ({e}); usando CPU", flush=True)
    if modelo is None:
        modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8", cpu_threads=os.cpu_count())
    for audio in audios:
        destino = os.path.join(a.salida, os.path.splitext(os.path.basename(audio))[0] + ".txt")
        if os.path.exists(destino):
            continue
        segmentos, _ = modelo.transcribe(cargar(audio), language="es", vad_filter=True, beam_size=1)
        with open(destino + ".part", "w", encoding="utf8") as fh:
            for s in segmentos:
                fh.write(f"[{int(s.start // 60):02d}:{int(s.start % 60):02d}] {s.text.strip()}\n")
        os.replace(destino + ".part", destino)
        print("listo", destino, flush=True)


if __name__ == "__main__":
    main()
