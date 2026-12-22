# STARK MULTIVERSO
# Sistema de gestión de héroes

universos = {
    "Tierra-616": ["Iron Man", "Thor", "Hulk"],
    "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
    "Tierra-199999": ["Spider-Man", "Ant-Man"],
    "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
    "Tierra-Mística": ["Doctor Strange", "Wong", "Bruja Escarlata"],
    "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
    "Tierra-Asgard": ["Thor", "Loki", "Valkyrie"]
}


def obtener_heroes(universo):
    """Devuelve los héroes de un universo."""
    return universos.get(universo, [])


def contar_heroes(universo):
    """Cuenta los héroes de un universo."""
    return len(obtener_heroes(universo))


def agregar_heroe(universo, heroe):
    """Incorpora un héroe a un universo."""
    if universo not in universos:
        universos[universo] = []
    if heroe not in universos[universo]:
        universos[universo].append(heroe)
    return universos[universo]


def existe_heroe(universo, heroe):
    """Comprueba si un héroe existe en un universo."""
    return heroe in obtener_heroes(universo)


def eliminar_heroe(universo, heroe):
    """Retira un héroe de un universo. Devuelve True si lo elimina y False si no existe."""
    if heroe in obtener_heroes(universo):
        universos[universo].remove(heroe)
        return True
    return False


if __name__ == "__main__":
    print("=== SISTEMA STARK MULTIVERSO ===")
    for nombre in universos:
        print(f"{nombre}: {contar_heroes(nombre)} héroes")
