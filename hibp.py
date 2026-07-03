import hashlib

import requests

API_URL = "https://api.pwnedpasswords.com/range/{}"
TIMEOUT = 10


class HIBPError(RuntimeError):
    pass


def check_pwned(password):
    if not password:
        return 0

    full_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = full_hash[:5], full_hash[5:]

    # k-anonymity: envia so o prefixo de 5 chars, compara o resto localmente
    try:
        resp = requests.get(
            API_URL.format(prefix),
            timeout=TIMEOUT,
            headers={"User-Agent": "password-analyzer"},
        )
        resp.raise_for_status()
    except requests.RequestException as exc:
        raise HIBPError(f"Falha ao consultar HIBP: {exc}") from exc

    for line in resp.text.splitlines():
        line_suffix, _, count = line.partition(":")
        if line_suffix == suffix:
            return int(count)
    return 0
