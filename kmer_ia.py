# 🧬 Generador de k-mers - Implementación final
#
# Propósito: Generar todos los k-mers posibles a partir de una secuencia de DNA
# Entradas: Secuencia de DNA (str) y tamaño del k-mer (int)
# Salidas: Lista de k-mers en orden de aparición

# ============================================================================
# FASE 1: FUNDACIÓN
# ============================================================================

# 1. Leer secuencia de DNA
dna_sequence = input("Ingrese la secuencia de ADN: ").strip()

# 2. Convertir a mayúsculas
dna_sequence = dna_sequence.upper()

# 3. Leer valor de k
k = input("Ingrese el valor de k: ").strip()

# 4. Convertir k a entero
k = int(k)

# 5. Inicializar variables de validación
valid_bases = "ATCGN"
invalid_characters = False

# ============================================================================
# FASE 2: VALIDACIÓN DE ENTRADA
# ============================================================================

# 6. Validar que la secuencia no esté vacía
if not dna_sequence:
    print("La secuencia de ADN no puede estar vacía.")
    exit()

# 7. Validar que la secuencia contiene solo bases válidas
for base in dna_sequence:
    if base not in valid_bases:
        invalid_characters = True
        break

if invalid_characters:
    print("La secuencia de ADN contiene caracteres inválidos.")
    exit()

# 8. Validar que k sea un entero positivo
if k <= 0:
    print("El valor de k debe ser un entero positivo.")
    exit()

# 9. Validar que k no sea mayor que la longitud de la secuencia
if k > len(dna_sequence):
    print("El valor de k no puede ser mayor a la longitud de la secuencia de ADN.")
    exit()

# ============================================================================
# FASE 3: GENERACIÓN DE K-MERS Y SALIDA
# ============================================================================

# 10. Inicializar lista de k-mers
kmers = []

# 11. Generar k-mers usando ventana deslizante
for i in range(len(dna_sequence) - k + 1):
    kmer = dna_sequence[i : i + k]
    kmers.append(kmer)

# 12. Formatear y mostrar la salida
print("\nLista completa de k-mers:")
for kmer in kmers:
    print(kmer)
