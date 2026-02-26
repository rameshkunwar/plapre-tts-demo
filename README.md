# Plapre Nano TTS Demo

A lightweight script to run the **Plapre Nano** text‑to‑speech model locally on an RTX 4070 (or similar GPU) under Ubuntu.  
The script includes fixes for vLLM compatibility with Python 3.13 and limits GPU memory usage to avoid OOM.

## Table of Contents
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Demo](#running-the-demo)
- [Configuration Options](#configuration-options)
- [Troubleshooting](#troubleshooting)

## Features
- Utilises the **Plapre Nano** model (`syvai/plapre-nano`) for fast, high‑quality speech synthesis.
- Automatically disables vLLM’s experimental V1 multiprocess engine (required for Python 3.13).
- Caps vLLM GPU memory usage to 60 % of the GPU (leaving room for the OS).
- Simple command‑line interface with customizable speaker, temperature, and sentence splitting.

## Prerequisites
- Ubuntu 22.04+ (or any Linux distro with NVIDIA driver support)
- NVIDIA GPU with at least **8 GB VRAM** (RTX 4070 works well)
- **CUDA 13.0** compatible driver (required for the PyTorch wheels used)
- Python **3.12** (3.13 did not worked for vLLM )

## Installation

1. **Clone the repository** (or copy the three files into a folder):
   ```bash
   git clone https://github.com/rameshkunwar/plapre-nano-demo.git
   cd plapre-nano-demo
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies** using the supplied `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

   - The `--extra-index-url` points pip to the CUDA 13.0‑optimized PyTorch wheels.
   - The Plapre library is installed directly from its GitHub repository.

## Running the Demo

```bash
python tts_nano.py
```

The script will:

1. Apply the vLLM environment fixes.
2. Load the **Plapre Nano** model into VRAM.
3. Synthesize the example Danish sentence.
4. Save the output audio to `nano_output.wav` in the current directory.

You should see console output similar to:

```
Loading Plapre Nano model into VRAM...
Generating speech for: 'Hej, dette er en test af Plapre Nano, der kører lokalt på mit RTX 4070 grafikkort i Ubuntu.'
Success! Audio generated in 2.34 seconds.
File saved to: /full/path/to/nano_output.wav