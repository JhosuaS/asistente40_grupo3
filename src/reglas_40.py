from src.estado import Estado40


def obtener_jugadas_legales(estado: Estado40) -> list[str]:
    """Retorna las cartas disponibles en la mano del jugador actual."""
    return list(estado.mano_jugador)


def resolver_captura(mesa: tuple[str, ...], carta_jugada: str, ultima_carta: str | None) -> dict:
    """
    Evalúa qué cartas de la mesa se capturan al lanzar `carta_jugada`.
    Aplica igualación directa, suma (2 cartas A..7) y escalera ascendente.
    
    Retorna:
        {
            "capturadas": tuple[str, ...],
            "mesa_restante": tuple[str, ...],
            "es_caida": bool,
            "es_limpia": bool,
            "puntos_ganados": int,
        }
    """
    raise NotImplementedError("Pendiente: implementar reglas de captura del 40.")


def aplicar_jugada(estado: Estado40, carta_jugada: str) -> Estado40:
    """Genera un nuevo Estado40 tras lanzar `carta_jugada` y actualizar mesa, memoria y puntos."""
    raise NotImplementedError("Pendiente: implementar transición de estado.")