from dataclasses import dataclass, field

ORDEN_CARTAS: tuple[str, ...] = ("A", "2", "3", "4", "5", "6", "7", "J", "Q", "K")

VALOR_SUMA: dict[str, int] = {
    "A": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
}

INDICE_ESCALERA: dict[str, int] = {carta: idx for idx, carta in enumerate(ORDEN_CARTAS)}

BARAJA_COMPLETA: list[str] = [carta for carta in ORDEN_CARTAS for _ in range(4)]


@dataclass(frozen=True)
class Estado40:
    """
    Representa el estado observable del juego del 40 en un turno dado.
    Es inmutable (frozen=True) para evitar efectos secundarios durante la búsqueda en árboles.
    """
    mano_jugador: tuple[str, ...]          # Cartas en mano del agente (5 a 1 cartas)
    posicion: int                          # Turno en la ronda: 1, 2, 3 o 4
    mesa: tuple[str, ...] = ()             # Cartas actualmente sobre la mesa
    ultima_carta: str | None = None        # Carta jugada inmediatamente antes (habilita caída)
    cartas_vistas: tuple[str, ...] = ()    # Memoria acumulativa de cartas ya jugadas/levantadas
    puntos_equipo: int = 0                 # Puntos tácticos acumulados en la mano (caídas/limpias)
    puntos_rival: int = 0                  # Puntos tácticos acumulados por el equipo rival
    carton_equipo: int = 0                 # Cantidad de cartas capturadas por nuestro equipo
    carton_rival: int = 0                  # Cantidad de cartas capturadas por los rivales

    def __post_init__(self) -> None:
        if self.posicion not in (1, 2, 3, 4):
            raise ValueError(f"Posición inválida: {self.posicion}. Debe ser 1, 2, 3 o 4.")
        if not (1 <= len(self.mano_jugador) <= 5):
            raise ValueError(f"La mano debe tener entre 1 y 5 cartas, tiene {len(self.mano_jugador)}.")