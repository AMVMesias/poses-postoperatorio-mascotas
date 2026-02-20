### output_image_1.png
```python
from IPython.display import Image, display

results_files = glob.glob(f'{RUNS_DIR}/dogs_cats_pose*/results.png')
if results_files:
    print("📈 Curvas de Entrenamiento:")
    display(Image(filename=results_files[-1], width=900))
...
```

### output_image_2.png
```python
import cv2

val_path = f'{YOLO_DATASET_DIR}/val/images'

if os.path.exists(val_path):
    val_images = glob.glob(f'{val_path}/*.jpg')[:6]

    if val_images:
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        axes = axes.flatten()

        for ax, img_path in zip(axes, val_images):
            results = model_trained(img_path, verbose=False)
            img_result = results[0].plot()
            img_result = cv2.cvtColor(img_result, cv2.COLOR_BGR2RGB)
            ax.imshow(img_resu
...
```

### output_image_3.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_4.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_5.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_6.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_7.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_8.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_9.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_10.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_11.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_12.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_13.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_14.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_15.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_16.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_17.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_18.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_19.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_20.png
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os

# Configurar estilo
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = '#f8f9fa'
plt.rcParams['grid.alpha'] = 0.3

# Crear carpeta para guardar gráficas
GRAFICAS_DIR = f'{PROJECT_DIR}/graficas_metricas'
os.makedirs(GRAFICAS_DIR, exist_ok=True)

# Buscar carpeta de resultados
runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(run
...
```

### output_image_21.png
```python
import pandas as pd
import numpy as np
from sklearn.metrics import confusion_matrix, classification_report
import seaborn as sns
import matplotlib.pyplot as plt

# ============================================
# PARTE 1: METRICAS DE YOLO (Deteccion + Keypoints)
# ============================================

runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(runs_dir))

if run_folders:
    latest_run = run_folders[-1]
    csv_file = os.path.join(latest_run, 'results.csv')

  
...
```

### output_image_22.png
```python
# ============================================
# PARTE 2: EVALUAR CLASIFICACION DE POSES
# ============================================

print("\n" + "="*70)
print("EVALUACION DE CLASIFICACION DE POSES")
print("="*70)

# Cargar modelo
model = YOLO(f'{MODELS_DIR}/dogs_cats_pose_best.pt')

# Procesar imágenes de validación
val_path = f'{YOLO_DATASET_DIR}/val/images'
val_images = glob.glob(f'{val_path}/*.jpg')[:50]  # Primeras 50 para test

predictions = []
image_paths = []

print(f"\nProcesando {l
...
```

### output_image_23.png
```python
import pandas as pd
import numpy as np
from sklearn.metrics import classification_report, confusion_matrix, precision_recall_fscore_support
import seaborn as sns
import matplotlib.pyplot as plt

# ============================================
# METRICAS COMPLETAS DEL MODELO
# ============================================

runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(runs_dir))

if run_folders:
    latest_run = run_folders[-1]
    csv_file = os.path.join(latest_run, 'resu
...
```

### output_image_24.png
```python
import pandas as pd
import numpy as np
from sklearn.metrics import classification_report, confusion_matrix, precision_recall_fscore_support
import seaborn as sns
import matplotlib.pyplot as plt

# ============================================
# METRICAS COMPLETAS DEL MODELO
# ============================================

runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(runs_dir))

if run_folders:
    latest_run = run_folders[-1]
    csv_file = os.path.join(latest_run, 'resu
...
```

### output_image_25.png
```python
import pandas as pd
import numpy as np
from sklearn.metrics import classification_report, confusion_matrix, precision_recall_fscore_support
import seaborn as sns
import matplotlib.pyplot as plt

# ============================================
# METRICAS COMPLETAS DEL MODELO
# ============================================

runs_dir = f'{RUNS_DIR}/dogs_cats_pose*'
run_folders = sorted(glob.glob(runs_dir))

if run_folders:
    latest_run = run_folders[-1]
    csv_file = os.path.join(latest_run, 'resu
...
```

