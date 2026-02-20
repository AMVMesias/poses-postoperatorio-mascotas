# 🐾 Poses Postoperatorio Mascotas - YOLOv8 Pose Estimation

![YOLOv8](https://img.shields.io/badge/YOLOv8-Pose_Estimation-blue?style=for-the-badge&logo=yolo)
![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-GPU_Accelerated-red?style=for-the-badge&logo=pytorch)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

Este repositorio documenta y contiene el código para el entrenamiento de un modelo de inteligencia artificial capaz de estimar las posturas en perros y gatos (*pose estimation*). Está diseñado específicamente para asistir en tareas de monitoreo postoperatorio o análisis de movilidad de mascotas.

El proyecto está construido utilizando **YOLOv8n-pose** y un subconjunto especialmente filtrado del famoso dataset **AP-10K**.

---

## 🚀 Características Principales

*   **Estimación de Postura (Pose Estimation):** Detecta hasta **17 puntos clave** (keypoints) del cuerpo del animal (ojos, nariz, patas, codos, rodillas, etc.).
*   **Dataset Especializado:** Se partió del dataset original AP-10K (Animal Pose 10K) y se realizó un profundo procesamiento para extraer, limpiar y adaptar **únicamente** instancias de Perros (Dog) y Gatos (Cat).
*   **Optimizado:** Entrenado sobre arquitecturas robustas usando GPUs de alto rendimiento (NVIDIA A100 - 80GB) por 150 épocas utilizando precisión mixta (AMP) y optimizador SGD.
*   **Métricas Sobresalientes:** 
    *   Cajas Delimitadoras (Bbox) **mAP50**: `0.974`
    *   Estimación de Postura (Pose) **mAP50**: `0.809`

---

## 📊 Dataset (AP-10K Filtrado)

El dataset original abarca múltiples especies de mamíferos. Para nuestro caso de uso enfocado en mascotas comunes, este proyecto filtró rigurosamente la metadata COCO original.

- **Total de Imágenes de Entrenamiento:** 2322 imágenes de alta calidad.
- **Set de Validación:** 330 imágenes.
- **Clases Consideradas:** `0: dog` (Perro), `1: cat` (Gato).
- **Formato Final:** Estructura nativa YOLO (`[clase, x_center, y_center, width, height, px1, py1, p_vis1, ...]`).

### Definición de Keypoints (17 Puntos)
La estructura sigue un array bidimensional `[17, 3]` mapeando coordenadas y visibilidad:
1. Ojo Izquierdo  2. Ojo Derecho  3. Nariz ... hasta completar patas, codos y articulaciones clave.

---

## 📈 Entrenamiento y Resultados del Modelo

Se emplearon las siguientes métricas e hiperparámetros base:

- **Modelo Base:** `yolov8n-pose.pt`
- **Tamaño de Imagen (imgsz):** 640px
- **Épocas:** 150
- **Optimizador:** SGD (Stochastic Gradient Descent)
- **Aumentación de Datos:** Mosaic activado, recortes, difuminado (`albumentations`).

El entrenamiento mostró una caída de pérdida (loss) constante y rápida estabilización del modelo debido a la correcta extracción inicial y limpieza del dataset.

### Curvas de Entrenamiento

*(Métricas de precisión, *recall*, mAP50 generadas durante el entrenamiento)*

![Métricas de Entrenamiento](assets/output_image_23.png)
*(Revisar la carpeta `assets/` para más curvas detalladas generadas directamente tras el entrenamiento).*

---

## 🛠️ Cómo Utilizar Este Proyecto

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/AMVMesias/poses-postoperatorio-mascotas.git
   cd poses-postoperatorio-mascotas
   ```

2. **Instalar Dependencias:**
   Asegúrate de contar con PyTorch configurado y ejecutar:
   ```bash
   pip install ultralytics gdown opencv-python matplotlib
   ```

3. **Inferencia de Ejemplo:**
   ```python
   from ultralytics import YOLO

   # Cargar el modelo entrenado (asegúrate de colocar el archivo .pt correcto)
   model = YOLO("models/dogs_cats_pose_best.pt")

   # Ejecutar inferencia en una foto
   results = model.predict("ruta/a/foto_mascota.jpg", save=True, imgsz=640)
   ```

---

## 📂 Organización del Repositorio

- `pet_pose_filtered.ipynb`: Jupyter notebook principal. Contiene todo el flujo: desde descarga, extracción de COCO, creación de `.yaml` para YOLO, entrenamiento exhaustivo, y validación visual.
- `extract_images.py`: Script auxiliar que permite recuperar métricas en formato imagen directamente del flujo output del notebook.
- `assets/`: Carpeta con gráficos renderizados generados durante las pruebas y validación del modelo.
- `README.md`: Este archivo principal de documentación.

---
**Desarrollado con pasión para mejorar el cuidado del postoperatorio y comportamiento biomecánico en animales de compañía.** 🐶❤️🐱
