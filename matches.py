from itertools import combinations


def generar_partidos(grupo):
    return list(combinations(grupo, 2))


def generar_categoria(nombre, grupos):

    partidos = []

    for numero_grupo, grupo in enumerate(grupos, start=1):

        cruces = generar_partidos(grupo)

        for a, b in cruces:

            partidos.append(
                {
                    "categoria": nombre,
                    "grupo": numero_grupo,
                    "pareja1": a,
                    "pareja2": b,
                }
            )

    return partidos