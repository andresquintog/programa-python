"""
Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
Problema 5: Horas trabajadas por recurso y clasificación de jornada laboral.
Autor: Yuberth Andrés Quinto González
"""

# ---------------- CONSTANTES ----------------
UMBRAL_HORAS = 40
NUM_DIAS = 5          # Lunes a Viernes
MAX_HORAS_DIA = 24

# ---------------- DATOS INICIALES ----------------
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_horas = [
    ["Ana",    8,  8,  8,  8,  8],
    ["Carlos", 9,  9,  8,  9,  8],
    ["Laura",  7,  8,  6,  8,  7],
    ["Miguel", 10, 9, 10,  8,  9],
]


# ---------------- FUNCIONES ----------------
def validar_matriz(matriz):
    """Verifica que cada fila tenga nombre + 5 valores numéricos entre 0 y 24."""
    for fila in matriz:
        if len(fila) != NUM_DIAS + 1:
            return False
        for horas in fila[1:]:
            if not isinstance(horas, (int, float)) or horas < 0 or horas > MAX_HORAS_DIA:
                return False
    return True


def calcular_total_horas(horas):
    """Suma las horas diarias de un recurso y retorna el total semanal."""
    total = 0
    for h in horas:
        total += h
    return total


def clasificar_jornada(total):
    """'Sobretiempo' si el total es mayor a 40; si no, 'Horario estándar'."""
    if total > UMBRAL_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def evaluar_recurso(fila):
    """Función principal del problema: suma las horas y clasifica la jornada.
    Retorna (nombre, total, clasificación)."""
    nombre = fila[0]
    total = calcular_total_horas(fila[1:])
    clasificacion = clasificar_jornada(total)
    return nombre, total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz con un while e imprime el informe semanal."""
    print("=" * 52)
    print("      INFORME DE JORNADA LABORAL SEMANAL")
    print("=" * 52)
    print(f"{'Recurso':<12}{'Total horas':<14}{'Clasificación'}")
    print("-" * 52)

    i = 0
    en_sobretiempo = 0
    while i < len(matriz):
        nombre, total, clasificacion = evaluar_recurso(matriz[i])
        print(f"{nombre:<12}{total:<14}{clasificacion}")
        if clasificacion == "Sobretiempo":
            en_sobretiempo += 1
        i += 1

    print("=" * 52)
    print(f"Umbral de sobretiempo: más de {UMBRAL_HORAS} horas semanales")
    print(f"Recursos en sobretiempo: {en_sobretiempo} de {len(matriz)}")


# ---------------- PROGRAMA PRINCIPAL ----------------
def main():
    if validar_matriz(matriz_horas):
        mostrar_informe(matriz_horas)
    else:
        print("Error: la matriz contiene datos inválidos.")


if __name__ == "__main__":
    main()
