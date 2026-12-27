import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

PRICES_PATH = Path("paliva/prices.json")
ONO_URL = "https://m.tank-ono.cz/cz/index.php?page=cenik"


def fetch_html(url: str) -> str:
    req = Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; PalivaMBBot/1.0)"
        },
    )
    with urlopen(req, timeout=20) as resp:
        raw = resp.read()
    # Tank ONO používá utf-8 nebo windows-1250
    for enc in ("utf-8", "cp1250", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="ignore")


def parse_ono_prices(html: str) -> dict:
    # Odstraníme HTML tagy a převedeme vše na prostý text
    text = re.sub(r"<[^>]+>", " ", html)
    text = re.sub(r"\s+", " ", text)

    n95_match = re.search(r"Natural\s*95[^0-9]{0,20}(\d{2}[.,]\d{2})", text, re.IGNORECASE)
    diesel_match = re.search(r"Diesel[^0-9]{0,20}(\d{2}[.,]\d{2})", text, re.IGNORECASE)

    result = {}
    if n95_match:
        result["n95"] = float(n95_match.group(1).replace(",", "."))
    if diesel_match:
        result["diesel"] = float(diesel_match.group(1).replace(",", "."))
    return result


def main() -> None:
    if PRICES_PATH.exists():
        data = json.loads(PRICES_PATH.read_text(encoding="utf-8"))
    else:
        data = {"updatedAt": None, "stations": {}}

    stations = data.setdefault("stations", {})

    try:
        html = fetch_html(ONO_URL)
        ono = parse_ono_prices(html)
        if "n95" in ono and "diesel" in ono:
            for sid in ("ono-sukorady", "ono-brno-modrice", "ono-sterboholy"):
                stations[sid] = {
                    "n95": ono["n95"],
                    "diesel": ono["diesel"],
                }
            print(f"ONO aktualizováno: N95={ono['n95']}, Diesel={ono['diesel']}")
        else:
            print("Nepodařilo se vyparsovat ceny Tank ONO ze stránky.")
    except Exception as exc:
        print(f"Chyba při stahování Tank ONO: {exc}")

    data["updatedAt"] = datetime.now(timezone.utc).isoformat()
    PRICES_PATH.parent.mkdir(parents=True, exist_ok=True)
    PRICES_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
