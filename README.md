# Laboratorio 10 - Modelos Generativos con Stable Diffusion

Este proyecto permite ejecutar la **Task 1** del Laboratorio 10 de Visión por Computadora.  
El objetivo es observar cómo un modelo de difusión va eliminando ruido dentro del **espacio latente** y cómo la imagen evoluciona paso a paso antes de ser convertida a píxeles por el VAE.

El código utiliza:

- Python
- PyTorch
- Hugging Face Diffusers
- Stable Diffusion
- GPU NVIDIA con CUDA, si está disponible
- MPS en Mac Apple Silicon, si está disponible
- CPU como última alternativa

---

## 1. Requisitos generales

Cada persona que quiera correr el proyecto en su computadora debe preparar su propio ambiente.

Debe tener instalado:

- Python 3.10 o superior
- Visual Studio Code
- Git, opcional
- Una cuenta de Hugging Face, si el modelo solicita autenticación
- GPU NVIDIA recomendada para Windows/Linux
- En Mac, preferiblemente chip Apple Silicon M1, M2, M3 o M4

---

## 2. Crear entorno virtual

### Windows

Abrir la terminal en Visual Studio Code y ejecutar:

```bash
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

## 3. Instalar PyTorch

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

## 4. Instalar librerías del proyecto

Después de instalar PyTorch, instalar las demás librerías:

```bash
pip install diffusers transformers accelerate safetensors pillow matplotlib huggingface_hub
```

---

## 5. Iniciar sesión en Hugging Face

Algunos modelos pueden pedir autenticación de Hugging Face.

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

## 6. Verificar GPU o aceleración disponible

Crear un archivo llamado `verificar_gpu.py` y colocar:

```python
import torch

print("CUDA disponible:")
print(torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU NVIDIA detectada:")
    print(torch.cuda.get_device_name(0))

    memoria_gb = torch.cuda.get_device_properties(0).total_memory / 1024 / 1024 / 1024
    print("VRAM aproximada en GB:")
    print(memoria_gb)

print("MPS disponible en Mac:")
print(torch.backends.mps.is_available())
```

Ejecutar:

```bash
python verificar_gpu.py
```

---

## 7. Configuración recomendada del dispositivo

En el código principal se recomienda usar esta lógica para que funcione en Windows, Mac o CPU:

```python
import torch

if torch.cuda.is_available():
    dispositivo = "cuda"
elif torch.backends.mps.is_available():
    dispositivo = "mps"
else:
    dispositivo = "cpu"

print("Dispositivo usado:")
print(dispositivo)
```

### Nota importante

Para el laboratorio, el enunciado solicita enviar el modelo a GPU usando `cuda`.  
Por eso, la opción ideal es usar una computadora con GPU NVIDIA o Google Colab con GPU NVIDIA.

En Mac puede correr con `mps`, pero técnicamente no sería CUDA.

---

## 8. Configuración según la tarjeta gráfica

### GPU potente: RTX 5070 Ti 16 GB VRAM o similar

Con una GPU potente se puede usar el código casi sin modificaciones:

```python
tipo_dato = torch.float16
dispositivo = "cuda"

pipe = pipe.to(dispositivo)
pipe.enable_attention_slicing()
```

Esta opción es la más recomendada porque permite trabajar con Stable Diffusion de forma más estable.

### GPU limitada: RTX 3050 Ti 4 GB VRAM o similar

Con una GPU de 4 GB de VRAM se debe cuidar más la memoria:

```python
tipo_dato = torch.float16

pipe = pipe.to(dispositivo)
pipe.enable_attention_slicing()
pipe.enable_vae_slicing()
```

También se recomienda cerrar programas pesados como:

- Navegador con muchas pestañas
- Discord
- Juegos
- Editores adicionales
- Programas de diseño
- Cualquier software que use GPU

Si aparece error de memoria, intentar reducir el tamaño de imagen o usar Google Colab.

---

## 9. Instalar desde requirements.txt

Si una persona ya tiene el proyecto preparado, puede generar un archivo con las librerías instaladas:

```bash
pip freeze > requirements.txt
```

Luego otra persona puede instalar las mismas librerías con:

```bash
pip install -r requirements.txt
```

Sin embargo, se recomienda instalar PyTorch aparte según el sistema operativo y la GPU, porque PyTorch cambia dependiendo de si se usa CUDA, MPS o CPU.

---

## 10. Estructura recomendada del proyecto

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

## 11. Ejecutar la Task 1

Cuando el ambiente ya esté listo, ejecutar:

```bash
python task1.py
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

---

## 12. Problemas comunes

### Error: CUDA out of memory

Significa que la tarjeta gráfica no tiene suficiente VRAM.

Soluciones:

```python
pipe.enable_attention_slicing()
pipe.enable_vae_slicing()
```

También cerrar otros programas pesados.

### Error: CUDA no disponible

Verificar que PyTorch se instaló con soporte para CUDA.

Ejecutar:

```python
import torch
print(torch.cuda.is_available())
```

Si devuelve `False`, revisar la instalación de PyTorch.

### Error al descargar modelo de Hugging Face

Iniciar sesión:

```bash
huggingface-cli login
```

o:

```bash
hf auth login
```

### En Mac no funciona CUDA

Es normal. Mac no usa CUDA.  
Debe usarse `mps` si está disponible:

```python
dispositivo = "mps"
```

---

## 13. Conclusión

Para este laboratorio, la mejor opción es ejecutar el proyecto en una computadora con GPU NVIDIA y CUDA.

Recomendación de hardware:

```text
Mejor opción: RTX 5070 Ti 16 GB VRAM
Opción limitada: RTX 3050 Ti 4 GB VRAM
Opción alternativa: Google Colab con GPU NVIDIA
Mac: posible con MPS, pero no cumple exactamente con CUDA
```

Con una GPU potente, el proceso será más estable, rápido y con menos errores de memoria.  
Con una GPU limitada, todavía es posible ejecutar el laboratorio, pero se deben activar optimizaciones de memoria y cerrar programas pesados.
