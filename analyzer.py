import math
from dataclasses import dataclass

LOWERCASE = 26
UPPERCASE = 26
DIGITS = 10
SYMBOLS = 33

BANDS = [
    (28, "Muito fraca"),
    (36, "Fraca"),
    (60, "Razoavel"),
    (128, "Forte"),
    (math.inf, "Muito forte"),
]


@dataclass
class StrengthResult:
    entropy_bits: float
    charset_size: int
    length: int
    label: str
    score: float

    @property
    def crack_time_human(self):
        return human_crack_time(self.entropy_bits)


def charset_size(password):
    size = 0
    if any(c.islower() for c in password):
        size += LOWERCASE
    if any(c.isupper() for c in password):
        size += UPPERCASE
    if any(c.isdigit() for c in password):
        size += DIGITS
    if any(not c.isalnum() for c in password):
        size += SYMBOLS
    return size


def calculate_entropy(password):
    if not password:
        return 0.0
    charset = charset_size(password)
    if charset == 0:
        return 0.0
    return len(password) * math.log2(charset)


def label_for(entropy):
    for threshold, label in BANDS:
        if entropy < threshold:
            return label
    return BANDS[-1][1]


def human_crack_time(entropy):
    # 10 bilhoes de tentativas/s (GPU), metade do espaco em media
    guesses_per_sec = 1e10
    total_guesses = 2 ** entropy / 2
    seconds = total_guesses / guesses_per_sec

    if seconds < 1:
        return "instantaneo"

    units = [
        ("segundos", 60),
        ("minutos", 60),
        ("horas", 24),
        ("dias", 365),
        ("anos", 100),
        ("seculos", 10),
        ("milenios", 1000),
    ]
    value = seconds
    unit_name = "segundos"
    for name, factor in units:
        if value < factor:
            unit_name = name
            break
        value /= factor
        unit_name = name

    if value > 1e6:
        return f"~{value:.0e} {unit_name}"
    return f"~{value:.1f} {unit_name}"


def analyze(password):
    entropy = calculate_entropy(password)
    charset = charset_size(password)
    label = label_for(entropy)
    score = min(entropy / 128.0, 1.0)
    return StrengthResult(
        entropy_bits=round(entropy, 1),
        charset_size=charset,
        length=len(password),
        label=label,
        score=score,
    )
