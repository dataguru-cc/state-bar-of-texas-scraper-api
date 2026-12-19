"""State Bar of Texas scraper API: DataGuru Python SDK example.

Runs DataGuru's State Bar of Texas APIs and prints the JSON they return:
  - Texas Attorneys: $0.001 per record returned ($1.00 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py texas-attorneys
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def texas_attorneys(dg):
    """Texas Attorneys: Search every member of the State Bar of Texas by bar card number, name, firm, city, ZIP, practice area, law school or status. Returns license date and status, firm, address, phone, website, practice areas, courts of admittance, law school and public discipline. Refreshed weekly from the Bar's public directory."""
    return dg.call(
        "texas-attorneys",
        city="Houston",
        page_size=5,
    )


EXAMPLES = {
    "texas-attorneys": texas_attorneys,
}
DEFAULT = ['texas-attorneys']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
