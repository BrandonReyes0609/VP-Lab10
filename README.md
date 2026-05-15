# Laboratorio 10 - Modelos Generativos con Stable Diffusion

Este proyecto permite ejecutar la **Task 1** del Laboratorio 10 de Visión por Computadora.


## 1. Crear entorno virtual

### Windows

Abrir la terminal en Visual Studio Code y ejecutar:

```bash
cd VP-Lab10
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
```

### Mac / Linux

Abrir la terminal en Visual Studio Code y ejecutar:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

---

## 2. Instalar PyTorch

PyTorch debe instalarse según el sistema operativo y la tarjeta gráfica.

### Windows con NVIDIA

Entrar a la página oficial de PyTorch:

```text
https://pytorch.org/get-started/locally/
```

Seleccionar:

```text
Windows
Pip
Python
CUDA
```

Copiar el comando que genera la página y ejecutarlo en la terminal.

Ejemplo aproximado:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

El comando puede cambiar según la versión de CUDA disponible, por eso se recomienda usar siempre el selector oficial de PyTorch.

### Mac

En Mac normalmente no se usa CUDA porque CUDA es para tarjetas NVIDIA.

En Mac con chip Apple Silicon se puede usar `mps`.

Instalar PyTorch desde el comando recomendado por la página oficial:

```text
https://pytorch.org/get-started/locally/
```

---

## 3. Instalar librerías del proyecto

Después de instalar PyTorch, instalar las demás librerías:

```bash
pip install diffusers transformers accelerate safetensors pillow matplotlib huggingface_hub
```

---

## 4. Iniciar sesión en Hugging Face

Primero crear una cuenta en:

```text
https://huggingface.co/
```

Luego crear un token en la configuración de la cuenta.

Después ejecutar uno de estos comandos:

```bash
huggingface-cli login
```

O el comando más nuevo:

```bash
hf auth login
```

Pegar el token cuando la terminal lo solicite.

---

## 5. Estructura recomendada del proyecto

```text
laboratorio_10/
│
├── task1.py
├── verificar_gpu.py
├── requirements.txt
├── README.md
│
└── salidas_task1/
    ├── paso_4.png
    ├── paso_10.png
    ├── paso_16.png
    ├── paso_20.png
    └── cuadricula_evolucion.png
```

---

## 6. Ejecutar la Task 1

Cuando el ambiente ya esté listo, ejecutar:

```bash
main.ipyunb
```

El programa debe generar una carpeta llamada:

```text
salidas_task1
```

Dentro de esa carpeta se guardarán las imágenes de evolución:

```text
paso_4.png
paso_10.png
paso_16.png
paso_20.png
cuadricula_evolucion.png
```
