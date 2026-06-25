import json
import os
import random
from typing import List, Optional


def _load_phrases():
    data_path = os.path.join(os.path.dirname(__file__), "data", "phrases.json")
    try:
        with open(data_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        # fallback minimal lists
        return {
            "excuse_beginnings": [
                "Devido a uma inconsistência de sincronização",
                "Em decorrência de um pico de latência",
                "Por conta de um desalinhamento de checksum"
            ],
            "technical_nouns": ["quantum", "matrix", "bus", "pipeline", "node"],
            "adjectives": ["assíncrono", "retroativo", "trans-dimensional", "determinístico"],
            "verbs": ["amplifica", "negocia", "recalibra", "agrega"],
            "serious_prefixes": ["Aviso:"],
            "serious_bodies": ["anomalia detectada no gerenciador de threads", "integridade de dados comprometida"],
        }


PHRASES = _load_phrases()


def _choice(list_or_empty: List[str], rng: random.Random) -> str:
    if not list_or_empty:
        return ""
    return rng.choice(list_or_empty)


def _maybe(rng: random.Random, prob: float = 0.5) -> bool:
    return rng.random() < prob


def _hex_id(rng: random.Random, length: int = 8) -> str:
    return "0x" + "".join(rng.choice("0123456789abcdef") for _ in range(length))


def _timestamp(rng: random.Random) -> str:
    # simple pseudo-timestamp
    hh = rng.randint(0, 23)
    mm = rng.randint(0, 59)
    ss = rng.randint(0, 59)
    return f"{hh:02d}:{mm:02d}:{ss:02d}"


def _natural_join(items: List[str]) -> str:
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " e " + items[-1]


def generate_excuse(seed: Optional[int] = None, verbosity: str = "medium") -> str:
    rng = random.Random(seed)
    # Structured, organic excuse. Adjust length by verbosity.
    b = _choice(PHRASES.get("excuse_beginnings", []), rng)
    observed = _choice(PHRASES.get("serious_bodies", []), rng)
    service = _choice(PHRASES.get("services", []), rng)
    cause = _choice(PHRASES.get("causes", []), rng)
    impact = _choice(PHRASES.get("impacts", []), rng)
    mitigation = _choice(PHRASES.get("mitigations", []), rng)
    contact = _choice(PHRASES.get("contacts", []), rng)

    # Compose natural sentences
    sentences = []
    # Intro / observation
    if verbosity == "low":
        # short single-sentence excuse
        short_verb = _choice(PHRASES.get("verbs", []), rng)
        short_adj = _choice(PHRASES.get("adjectives", []), rng)
        return f"{b}: detectado {short_verb} {short_adj} no {service}. (id={_hex_id(rng,8)})"

    sentences.append(f"{b}, {observed} no {service}.")

    # Hypothesis/Root cause
    if cause:
        # verbosity affects how explicit the cause/impact sentence is
        if verbosity == "medium":
            sentences.append(f"Suspeita-se de {cause} no {service}, o que tem causado {impact}.")
        else:
            sentences.append(f"Investigação indica {cause}, resultando em {impact}.")
    else:
        sentences.append(f"Hipótese inicial aponta para comportamento inesperado no {service}.")

    # Impact detail and mitigation
    if mitigation and _maybe(rng, 0.8):
        if verbosity == "high":
            sentences.append(f"Como mitigação imediata, {mitigation} e monitoramento contínuo será realizado.")
        else:
            sentences.append(f"Como mitigação, {mitigation}.")

    # Add telemetry details naturally
    details = []
    if _maybe(rng, 0.6):
        details.append(f"logs correlacionados: { _hex_id(rng,10) }")
    if _maybe(rng, 0.5):
        details.append(f"amplitude de erro: {rng.randint(3, 47)}%")
    if _maybe(rng, 0.4):
        details.append(f"pico observado às {_timestamp(rng)}")
    if details:
        if verbosity == "high":
            sentences.append("Dados observáveis: " + _natural_join(details) + ".")
        else:
            # keep a single compact detail
            sentences.append(f"Observáveis: {details[0]}.")

    # Next steps / contact
    if verbosity == "low":
        sentences.append(f"{contact} notificado para análise.")
    else:
        sentences.append(f"Próximo passo: investigação profunda pela {contact} e acompanhamento até resolução.")

    # Optionally append an ID and return as a coherent paragraph
    report_id = _hex_id(rng, 12)
    paragraph = " ".join(sentences) + f" (report_id={report_id})"
    return paragraph


def generate_technobabble(seed: Optional[int] = None, verbosity: str = "medium") -> str:
    rng = random.Random(seed)
    parts = []
    min_parts = 1 if verbosity == "low" else 2
    max_parts = 3 if verbosity == "low" else (5 if verbosity == "medium" else 8)
    for _ in range(rng.randint(min_parts, max_parts)):
        adj = _choice(PHRASES.get("adjectives", []), rng)
        noun = _choice(PHRASES.get("technical_nouns", []), rng)
        verb = _choice(PHRASES.get("verbs", []), rng)
        if _maybe(rng, 0.25):
            # add small hex id or code
            parts.append(f"{adj} {noun} {verb} (id={_hex_id(rng,6)})")
        else:
            parts.append(f"{adj} {noun} {verb}")
    # join into a pseudo-technical phrase with variable separators
    sep = ", " if _maybe(rng, 0.7) else " — "
    end = "." if _maybe(rng, 0.9) else "..."
    if verbosity == "low":
        # even shorter: single clause with connector+adjective pattern
        parts_short = []
        for _ in range(rng.randint(1, 2)):
            adj = _choice(PHRASES.get("adjectives", []), rng)
            verb = _choice(PHRASES.get("verbs", []), rng)
            connector = _choice(PHRASES.get("connectors", []), rng)
            noun = _choice(PHRASES.get("technical_nouns", []), rng)
            parts_short.append(f"{verb} {connector} {adj} {noun}")
        return ", ".join(parts_short) + "."
    return sep.join(parts) + end


def generate_serious(seed: Optional[int] = None, verbosity: str = "medium") -> str:
    rng = random.Random(seed)
    prefix = _choice(PHRASES.get("serious_prefixes", ["Atenção:"] ), rng)
    body = _choice(PHRASES.get("serious_bodies", []), rng)
    detail = generate_technobabble(rng.randint(0, 999999), verbosity="low")
    # sometimes include an urgent code or cluster id
    suffix = ""
    if _maybe(rng, 0.4):
        suffix = f" ID={_hex_id(rng,8)}"
    if verbosity == "low":
        # short serious: prefix + body + id
        return f"{prefix} {body}.{suffix}"
    return f"{prefix} {body}.{suffix} {detail}"


def generate(mode: str = "technobabble", seed: Optional[int] = None, count: int = 1, verbosity: str = "low") -> List[str]:
    """Generate `count` items for given mode. Default verbosity is 'low' for concise output.
    """
    out = []
    for i in range(count):
        s = None
        # mix seed with index for multiple outputs
        actual_seed = None if seed is None else (seed + i)
        if mode == "excuse":
            s = generate_excuse(actual_seed, verbosity=verbosity)
        elif mode == "serious":
            s = generate_serious(actual_seed, verbosity=verbosity)
        else:
            s = generate_technobabble(actual_seed, verbosity=verbosity)
        out.append(s)
    return out


if __name__ == "__main__":
    for line in generate("technobabble", seed=42, count=5):
        print(line)
