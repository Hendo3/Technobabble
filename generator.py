import json
import os
import random
from typing import List, Optional

from . import config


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


def _color(text: str, color: str) -> str:
    return f"{color}{text}{config.NC}"


def _color_label(label: str) -> str:
    return _color(label, config.YELLOW)


def _color_id(h: str) -> str:
    return _color(h, config.CYAN)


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
        hid = _hex_id(rng, 8)
        return f"{b}: detectado {short_verb} {short_adj} no { _color(service, config.CYAN) }. (id={_color_id(hid)})"

    # build multi-line structured excuse for medium/high
    lines = []
    lines.append(f"{_color(config.BOLD + config.YELLOW + b, '')}, {_color(observed, config.DIM)} no {_color(service, config.CYAN)}.")

    # Hypothesis/Root cause
    if cause:
        # color cause and impact
        cause_col = _color(cause, config.RED)
        impact_col = _color(impact, config.RED)
        if verbosity == "medium":
            lines.append(f"Suspeita-se de {cause_col} no {_color(service, config.CYAN)}, o que tem causado {impact_col}.")
        else:
            lines.append(f"Investigação indica {cause_col}, resultando em {impact_col}.")
    else:
        lines.append(f"Hipótese inicial aponta para comportamento inesperado no {_color(service, config.CYAN)}.")

    # Impact detail and mitigation
    if mitigation and _maybe(rng, 0.8):
        mit_col = _color(mitigation, config.GREEN)
        if verbosity == "high":
            lines.append(f"Como mitigação imediata, {mit_col} e monitoramento contínuo será realizado.")
        else:
            lines.append(f"Como mitigação, {mit_col}.")

    # Add telemetry details naturally
    details = []
    if _maybe(rng, 0.6):
        details.append(f"logs correlacionados: {_color_id(_hex_id(rng,10))}")
    if _maybe(rng, 0.5):
        details.append(f"amplitude de erro: {_color(str(rng.randint(3, 47)) + '%', config.YELLOW)}")
    if _maybe(rng, 0.4):
        details.append(f"pico observado às {_color(_timestamp(rng), config.DIM)}")
    if details:
        if verbosity == "high":
            lines.append(_color_label("Dados observáveis:") + " " + _natural_join(details) + ".")
        else:
            # keep a single compact detail
            lines.append(_color_label("Observáveis:") + " " + details[0] + ".")

    # Next steps / contact
    if verbosity == "low":
        lines.append(f"{_color(contact, config.GREEN)} notificado para análise.")
    else:
        lines.append(f"Próximo passo: investigação profunda pela {_color(contact, config.GREEN)} e acompanhamento até resolução.")

    # Optionally append an ID and return as a coherent paragraph
    report_id = _hex_id(rng, 12)
    lines.append(_color_label("report_id:") + f" {_color_id(report_id)}")
    # separate sections with blank lines for readability on medium/high
    return "\n\n".join(lines)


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
            parts.append(f"{adj} {_color(noun, config.CYAN)} {verb} (id={_color_id(_hex_id(rng,6))})")
        else:
            parts.append(f"{adj} {_color(noun, config.CYAN)} {verb}")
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
            parts_short.append(f"{verb} {connector} {adj} {_color(noun, config.CYAN)}")
        return ", ".join(parts_short) + "."
    # for medium/high, present as one or multiple lines for readability
    if verbosity == "high":
        return (sep.join(parts) + end).replace(sep, "\n")
    return sep.join(parts) + end


def generate_serious(seed: Optional[int] = None, verbosity: str = "medium") -> str:
    rng = random.Random(seed)
    prefix = _choice(PHRASES.get("serious_prefixes", ["Atenção:"] ), rng)
    body = _choice(PHRASES.get("serious_bodies", []), rng)
    detail = generate_technobabble(rng.randint(0, 999999), verbosity="low")
    # sometimes include an urgent code or cluster id
    suffix = ""
    if _maybe(rng, 0.4):
        suffix = f" ID={_color_id(_hex_id(rng,8))}"
    # compose multi-line serious message for medium/high verbosity
    p = f"{config.BOLD}{config.RED}{prefix}{config.NC}"
    b = f"{config.DIM}{body}{config.NC}"
    if verbosity == "low":
        # short serious: prefix + body + id
        return f"{p} {b}.{suffix}"
    # medium/high: include detail and clearer separators
    lines = [f"{p} {b}.{suffix}", _color_label("Detalhe técnico:") + f" {detail}"]
    if verbosity == "high":
        lines.append(_color_label("Ação recomendada:") + f" Contato: {_color('suporte', config.GREEN)}")
    return "\n\n".join(lines)


def generate(mode: str = "excuse", seed: Optional[int] = None, count: int = 1, verbosity: str = "low") -> List[str]:
    """Generate `count` items for given mode. Default verbosity is 'low' for concise output.
    """
    out = []
    # use a root RNG to derive per-item seeds deterministically from `seed`
    root_rng = random.Random(seed)
    for _ in range(count):
        item_seed = None if seed is None else root_rng.getrandbits(64)
        if mode == "excuse":
            s = generate_excuse(item_seed, verbosity=verbosity)
        elif mode == "serious":
            s = generate_serious(item_seed, verbosity=verbosity)
        else:
            s = generate_technobabble(item_seed, verbosity=verbosity)
        out.append(s)
    return out


if __name__ == "__main__":
    for line in generate("technobabble", seed=42, count=5):
        print(line)
