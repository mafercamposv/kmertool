# 🧬 Proyecto: Generador de k-mers

---

## 📌 Fase 1 — Análisis del problema

### 🎯 Propósito
Desarrollar un programa en Python que genere todos los k-mers posibles a partir de una secuencia de DNA, mostrando únicamente la lista completa de k-mers.

---

### 📥 Entradas

1. **Secuencia de DNA** (`str`)
   - Caracteres permitidos: A, T, C, G, N
   - No debe estar vacía

2. **Tamaño del k-mer (k)** (`int`)
   - Debe cumplir:
     - k > 0
     - k ≤ longitud de la secuencia

---

### 📤 Salidas

- Lista de k-mers en orden de aparición

Ejemplo:

```
Input:
ATGCN
k = 3

Output:
ATG, TGC, GCN
```

---

### 🔍 Descomposición lógica del problema

1. **Entrada**
   - Leer secuencia
   - Leer valor de k

2. **Validación**
   - Secuencia no vacía
   - Caracteres válidos (A, T, C, G, N)
   - k válido

3. **Procesamiento**
   - Aplicar ventana deslizante
   - Extraer subsecuencias de longitud k

4. **Salida**
   - Mostrar lista de k-mers

---

## 📌 Fase 2 — Diseño del programa

### 🧩 Enfoque

- Paradigma: Procedural
- Implementación: Script lineal
- Sin uso de funciones
- Entrada interactiva con `input()`

---

### 🏗️ Estructura del flujo

1. Leer entrada
2. Validar secuencia
3. Validar k
4. Generar k-mers
5. Mostrar resultados

---

### 🧠 Variables principales

- `sequence` (str)
- `k` (int)
- `kmers` (list)

---

### 🔄 Diagrama de flujo (Mermaid)

```mermaid
flowchart TD
    A[Inicio] --> B[Leer secuencia]
    B --> C[Leer k]
    C --> D[Validar secuencia]

    D -->|Inválida| E[Error y terminar]
    D -->|Válida| F[Validar k]

    F -->|Inválido| E
    F -->|Válido| G[Generar k-mers]

    G --> H[Mostrar resultados]
    H --> I[Fin]
```

---

### 🔍 Lógica interna

#### Validación de secuencia
- Verificar que cada carácter pertenezca a: A, T, C, G, N

#### Validación de k
- k > 0
- k ≤ longitud de la secuencia

#### Generación de k-mers

```python
for i in range(len(sequence) - k + 1):
    kmer = sequence[i:i+k]
```

---

### 🔄 Diagrama detallado (Mermaid)

```mermaid
flowchart TD
    A[Inicio] --> B[Input secuencia]
    B --> C[Input k]

    C --> D{Secuencia vacía?}
    D -->|Sí| X[Error]
    D -->|No| E{Caracter válido?}

    E -->|No| X
    E -->|Sí| F{k válido?}

    F -->|No| X
    F -->|Sí| G[Inicializar lista kmers]

    G --> H[Loop i = 0 → len(seq)-k]
    H --> I[Extraer seq[i:i+k]]
    I --> J[Agregar a lista]
    J --> H

    H --> K[Imprimir kmers]
    K --> L[Fin]
```

---

### 🧱 Decisiones de diseño

- Script único sin modularización
- Validaciones inline
- Uso de lista para almacenar resultados
- Se permite el carácter 'N'
- Salida simple por consola

---

### ⚠️ Nota técnica

Este diseño es intencionalmente no modular. Es adecuado para:
- Scripts académicos
- Prototipos
- Tareas rápidas

Pero no es ideal para:
- Testing automatizado
- Reutilización de código
- Escalabilidad

---

✅ Documento listo para continuar a implementación (Fase 3)
