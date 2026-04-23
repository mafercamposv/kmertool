# 🧪 Casos de prueba — Generador de k-mers

Este documento contiene los casos de prueba funcionales para validar el correcto comportamiento del programa generador de k-mers.

---

## 📌 Consideraciones generales

- Caracteres válidos: A, T, C, G, N
- La secuencia no debe estar vacía
- El valor de k debe cumplir:
  - k > 0
  - k ≤ longitud de la secuencia

---

## 📋 Tabla de casos de prueba

| Caso | Secuencia | k | Descripción | Resultado esperado |
|------|----------|---|------------|-------------------|
| 1 | ATGCGT | 3 | Caso típico | ATG, TGC, GCG, CGT |
| 2 | AAAAA | 2 | Repeticiones | AA, AA, AA, AA |
| 3 | ATGC | 4 | k igual a longitud | ATGC |
| 4 | ATGC | 5 | k mayor que longitud | Error |
| 5 | ATBX | 2 | Caracter inválido | Error |
| 6 | "" | 3 | Secuencia vacía | Error |
| 7 | ATGC | 0 | k inválido (cero) | Error |
| 8 | ATGCN | 3 | Contiene N | ATG, TGC, GCN |
| 9 | NNNN | 2 | Solo Ns | NN, NN, NN |

---

## 🔍 Notas adicionales

- Los k-mers se generan usando una ventana deslizante.
- El carácter 'N' se considera válido y se mantiene en los resultados.
- No se eliminan duplicados.
- La salida se muestra en orden de aparición.

---

## ✅ Uso sugerido

Estos casos pueden utilizarse para:
- Validación manual
- Pruebas unitarias futuras
- Verificación de regresión

