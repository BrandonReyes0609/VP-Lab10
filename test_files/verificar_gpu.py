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