from src.estado import Estado40

PESOS_INICIALES: dict[str, float] = {
    "w1_puntos": 10.0,       # Caída (+2) y Limpia (+2) tienen máximo impacto directo
    "w2_carton": 0.5,        # Cada carta capturada aporta al conteo de cartón
    "w3_riesgo_caida": 4.0,  # Penaliza dejar una carta vulnerable en mesa al rival
    "w4_sinergia": 1.5,      # Premia conservar pares que suman o forman escalera en mano
}


def evaluar_estado(estado: Estado40, pesos: dict[str, float] = PESOS_INICIALES) -> float:
    """
    Calcula f_eval(s) = w1*Puntos - w3*RiesgoCaidaRival + w2*Carton + w4*SinergiaMano.
    """
    raise NotImplementedError("Pendiente (Jair): implementar heurística táctica.")