# 🐾 Poses Postoperatorio Mascotas - YOLOv8 Pose Estimation

![YOLOv8](https://img.shields.io/badge/YOLOv8-Pose_Estimation-blue?style=for-the-badge&logo=yolo)
![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-GPU_Accelerated-red?style=for-the-badge&logo=pytorch)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

Este repositorio documenta el entrenamiento y validación de un modelo **YOLOv8n-pose** para estimación de postura animal con **17 keypoints**, aplicado al contexto de monitoreo postoperatorio.

Todas las métricas y figuras de este README fueron extraídas de los outputs de `pet_pose_filtered.ipynb`.

---

## 🚀 Características Principales

- **Estimación de postura:** detección de bounding boxes + 17 keypoints.
- **Entrenamiento especializado:** AP-10K filtrado y convertido a formato YOLO Pose.
- **Entrenamiento optimizado:** 150 épocas en **NVIDIA A100 80GB** con `SGD` + `AMP`.
- **Resultado final (epoch 149):** `Box mAP@50 = 0.9718` y `Pose mAP@50 = 0.7851`.

---

## 📊 Dataset (AP-10K Filtrado)

### Resumen de particiones

| Campo | Valor |
|---|---|
| Imágenes train | 2322 |
| Imágenes val | 330 |
| Imágenes test | 661 |
| Total filtrado | 3313 |
| Total dataset original (referenciado en salida) | 7023 |
| % filtrado (train dogs/cats vs total) | 33.1% |
| Keypoints por instancia | 17 |
| Clases YOLO | `0: dog`, `1: cat` |

### Transparencia taxonómica (IDs AP-10K agrupados)

| Grupo | IDs / categorías |
|---|---|
| Canidae agregados en clase `dog` | 7 arctic fox, 8 dog, 9 fox, 10 wolf |
| Felidae agregados en clase `cat` | 23 bobcat, 24 cat, 25 cheetah, 26 jaguar, 27 king cheetah, 28 leopard, 29 lion, 30 panther, 31 snow leopard, 32 tiger |

### Conteos reportados durante conversión (instancias anotadas)

| Split | Imágenes procesadas | Instancias `dog` | Instancias `cat` |
|---|---:|---:|---:|
| train | 2322 | 1130 | 1457 |
| val | 330 | 160 | 206 |
| test | 661 | 322 | 420 |

> Nota: los conteos `dog/cat` del log de conversión corresponden a **instancias anotadas**, no a imágenes únicas por clase.

---

## 🧪 Configuración de Entrenamiento

- **Modelo base:** `yolov8n-pose.pt`
- **Épocas:** 150
- **Resolución (`imgsz`):** 640
- **Batch:** 550
- **Optimizador:** `SGD`
- **AMP:** activado
- **Augmentations relevantes:** `mosaic=True`, albumentations (blur/gray/CLAHE)
- **Hardware reportado:** NVIDIA-SMI 550.54.15, CUDA 12.4, GPU `NVIDIA A100-SXM4-80GB`
- **Stack reportado:** Ultralytics 8.4.12, torch 2.9.0+cu126

---

## 📈 Resultados del Modelo

### Resultados finales (epoch 149)

| Métrica | Valor |
|---|---:|
| Box Precision | 0.9592 |
| Box Recall | 0.9224 |
| Box mAP@50 | 0.9718 |
| Box mAP@50-95 | 0.7541 |
| Pose Precision | 0.8624 |
| Pose Recall | 0.8171 |
| Pose mAP@50 | 0.7851 |
| Pose mAP@50-95 | 0.3612 |
| Box F1 (derivado) | 0.9404 |
| Pose F1 (derivado) | 0.8391 |

### Mejores valores por métrica (durante entrenamiento)

| Métrica | Mejor valor (epoch) |
|---|---:|
| Box Precision | 0.9725 (130) |
| Box Recall | 0.9382 (136) |
| Box mAP@50 | 0.9753 (139) |
| Box mAP@50-95 | 0.7648 (135) |
| Pose Precision | 0.8727 (140) |
| Pose Recall | 0.8260 (122) |
| Pose mAP@50 | 0.7927 (140) |
| Pose mAP@50-95 | 0.3630 (136) |
| Box F1 (derivado) | N/A |
| Pose F1 (derivado) | N/A |

### Curvas registradas (18 métricas)

| Archivo | Valor final | Mejor valor (epoch) |
|---|---:|---:|
| `01_train_box_loss` | 0.5645 | 0.5645 (150) |
| `02_train_pose_loss` | 2.3581 | 2.3136 (147) |
| `03_train_kobj_loss` | 0.3237 | 0.2999 (139) |
| `04_train_cls_loss` | 0.3861 | 0.3861 (150) |
| `05_train_dfl_loss` | 1.1715 | 1.1583 (148) |
| `06_val_box_loss` | 0.8111 | 0.7994 (135) |
| `07_val_pose_loss` | 2.9096 | 2.8991 (136) |
| `08_val_kobj_loss` | 0.3206 | 0.3206 (150) |
| `09_val_cls_loss` | 0.4607 | 0.4527 (135) |
| `10_val_dfl_loss` | 1.4110 | 1.4002 (135) |
| `11_precision_boxes` | 0.9592 | 0.9725 (130) |
| `12_recall_boxes` | 0.9224 | 0.9382 (136) |
| `13_mAP50_boxes` | 0.9718 | 0.9753 (139) |
| `14_mAP50-95_boxes` | 0.7541 | 0.7648 (135) |
| `15_precision_keypoints` | 0.8624 | 0.8727 (140) |
| `16_recall_keypoints` | 0.8171 | 0.8260 (122) |
| `17_mAP50_keypoints` | 0.7851 | 0.7927 (140) |
| `18_mAP50-95_keypoints` | 0.3612 | 0.3630 (136) |

---

## 🖼️ Visualizaciones Principales

### 1) Curvas globales de entrenamiento
![Curvas globales](assets/output_image_1.png)

### 2) Predicciones cualitativas en validación
![Predicciones validación](assets/output_image_2.png)

### 3) Barras comparativas de métricas (Boxes vs Keypoints)
![Barras métricas](assets/output_image_23.png)

### 4) Matriz de confusión (Perro vs Gato)
![Matriz de confusión](assets/output_image_24.png)

### 5) Distribución y confianza de poses predichas
![Distribución y confianza de poses](assets/output_image_25.png)

---

## 🧭 Clasificación de Poses (Exploratoria, sin Ground Truth)

> Advertencia: esta sección **no** es un benchmark supervisado de clasificación de poses.  
> Sin etiquetas reales manuales no se deben reportar `precision/recall/F1` de poses.

### Muestra de 50 imágenes de validación

| Pose predicha | Conteo | % |
|---|---:|---:|
| EN MOVIMIENTO | 30 | 60.0% |
| ACOSTADO | 14 | 28.0% |
| PARADO | 4 | 8.0% |
| SENTADO | 2 | 4.0% |

### Muestra aleatoria de 100 imágenes de validación

- Poses detectadas: **99/100**
- Confianza promedio global: **0.674**

| Pose predicha | Conteo | % | Confianza media |
|---|---:|---:|---:|
| ACOSTADO | 33 | 33.3% | 0.92 |
| SENTADO | 8 | 8.1% | 0.77 |
| PARADO | 4 | 4.0% | 0.82 |
| EN MOVIMIENTO | 54 | 54.5% | 0.50 |
| DESCONOCIDA | 0 | 0.0% | 0.00 |

---

## 📦 Exportación ONNX

| Campo | Valor |
|---|---|
| Estado | Exportación exitosa |
| Ruta | `/content/drive/MyDrive/PetPoseMonitor_Filtered/models/dogs_cats_pose_best.onnx` |
| Tamaño | 13.04 MB (log de export: 13.0 MB redondeado) |
| Validación | Modelo ONNX válido |

---

## 🛠️ Cómo Utilizar Este Proyecto

1. **Clonar el repositorio**
   ```bash
   git clone https://github.com/AMVMesias/poses-postoperatorio-mascotas.git
   cd poses-postoperatorio-mascotas
   ```

2. **Instalar dependencias**
   ```bash
   pip install ultralytics gdown opencv-python matplotlib
   ```

3. **Inferencia con el modelo `.pt` (ruta exacta usada en Colab)**
   ```python
   from ultralytics import YOLO

   model = YOLO('/content/drive/MyDrive/PetPoseMonitor_Filtered/models/dogs_cats_pose_best.pt')
   results = model.predict('ruta/a/foto_mascota.jpg', save=True, imgsz=640)
   ```

4. **Inferencia con el modelo ONNX exportado**
   ```python
   from ultralytics import YOLO

   model = YOLO('/content/drive/MyDrive/PetPoseMonitor_Filtered/models/dogs_cats_pose_best.onnx')
   results = model('ruta/a/foto_mascota.jpg')
   ```

---

## 📂 Organización del Repositorio

- `pet_pose_filtered.ipynb`: notebook principal (descarga, filtrado, conversión, entrenamiento, validación y exportación).
- `extract_images.py`: extrae imágenes `image/png` desde outputs del notebook.
- `image_map.md`: mapeo de imágenes extraídas con contexto de celda.
- `assets/`: visualizaciones exportadas desde outputs del notebook.
- `README.md`: documentación técnica consolidada.

---

**Desarrollado para apoyar análisis de movilidad y monitoreo postoperatorio en animales de compañía.**
