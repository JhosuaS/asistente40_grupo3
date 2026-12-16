from collections import Counter
from src.estado import BARAJA_COMPLETA, Estado40


def obtener_dominio_cartas_desconocidas(estado: Estado40) -> list[str]:
    """
    Reducción de dominio (Cap. 5): retorna la lista exacta de cartas aún no vistas
    restando mano_jugador, mesa y cartas_vistas de la baraja de 40 cartas.
    """
    conteo_total = Counter(BARAJA_COMPLETA)
    conocidas = list(estado.mano_jugador) + list(estado.mesa) + list(estado.cartas_vistas)
    conteo_conocidas = Counter(conocidas)

    desconocidas: list[str] = []
    for carta, cantidad in conteo_total.items():
        restantes = cantidad - conteo_conocidas.get(carta, 0)
        if restantes > 0:
            desconocidas.extend([carta] * restantes)
    return desconocidas


def recomendar_expectiminimax(estado: Estado40, k_muestras: int = 50, profundidad: int = 4) -> list[dict]:
    """
    Muestrea K escenarios de manos rivales desde el dominio reducido y retorna
    el ranking ordenado de cartas con media, desviación estándar y justificación.
    """
    raise NotImplementedError("Pendiente (Justin): implementar determinización MC.")