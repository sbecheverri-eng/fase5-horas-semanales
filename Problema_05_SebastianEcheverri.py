# Estudiante: Sebastián Echeverri Montoya
# Grupo: 213022A_2204
"""Problema 5: total semanal y clasificación de jornada."""


def calcular_jornada(horas):
    """Retorna el total de cinco días y su clasificación."""
    total = sum(horas)
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total, clasificacion


def main():
    recursos = [
        ["Ana", 8, 8, 8, 8, 8],
        ["Luis", 9, 9, 8, 9, 8],
        ["Marta", 7, 7, 7, 7, 7],
        ["Carlos", 8.5, 8, 8, 8, 8],
    ]
    print("INFORME SEMANAL DE HORAS")
    print(f"{'Recurso':<12}{'Total (h)':>10}  Clasificación")
    for recurso in recursos:
        nombre = recurso[0]
        horas = recurso[1:]
        total, clasificacion = calcular_jornada(horas)
        print(f"{nombre:<12}{total:>10g}  {clasificacion}")


if __name__ == "__main__":
    main()
