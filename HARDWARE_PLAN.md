# HARDWARE_PLAN - AulaPlan AI Local (Colegio Valle Verde)

## Perfil de mi equipo
- Sistema operativo: Windows 10 (64 bits)
- CPU: Intel(R) Core(TM) i7-6700HQ CPU @ 2.60GHz
- GPU.0: Intel(R) HD Graphics 530 (iGPU)
- GPU.1: NVIDIA GeForce GTX 960M (dGPU)
- NPU: No detectada
- RAM total: 16 GB

## Modelo, precisión y runtime
- Modelo principal: Qwen3-1.7B-int4-ov (OpenVINO GenAI, INT4)
- Modelo ligero de referencia: Qwen3-0.6B-int4 (0.42 GB en disco; carga 34.8 s, 6.4 tokens/s en CPU)
- Estimación de memoria (M = P x (Q/8) x 1.2):
  - Qwen3-1.7B INT4: 2.0 x 0.5 x 1.2 = 1.2 GB aprox.
  - Qwen3-0.6B INT4: 0.8 x 0.5 x 1.2 = 0.48 GB aprox.
- Runtime elegido: OpenVINO GenAI en CPU (modelo incrustado en Python, sin Docker ni puerto HTTP abierto).
- Opción en la nube si no cupiera en un equipo limitado: VM solo CPU (4-8 vCPU, 16 GB RAM) bajo demanda.

## Hipótesis de compresión
Si cambio de FP16 a INT4, el tamaño del modelo baja drásticamente y cabe bajo el 75% de la RAM del equipo, aceptando mayor latencia en CPU y posibles imprecisiones en cruces largos de texto.
