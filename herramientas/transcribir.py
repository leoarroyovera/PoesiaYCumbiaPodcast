"""Transcribe audios del podcast con faster-whisper (CPU), con minutaje.

Uso:
    python herramientas/transcribir.py <audio o carpeta> <carpeta de salida> [--modelo small]

Escribe un .txt por audio con líneas "[mm:ss] texto". Si el .txt ya existe, lo salta.
Decodifica con ffmpeg (la versión instalada de PyAV choca con faster-whisper al abrir archivos).
"""
import argparse
import os
import subprocess

import numpy as np
from faster_whisper import WhisperModel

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
    a = p.parse_args()

    if os.path.isdir(a.entrada):
        audios = [os.path.join(a.entrada, f) for f in sorted(os.listdir(a.entrada)) if f.lower().endswith(EXTENSIONES)]
    else:
        audios = [a.entrada]
    os.makedirs(a.salida, exist_ok=True)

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
