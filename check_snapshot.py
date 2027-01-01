"""Check selected LF checkout bytes. Run from the repository root."""
from hashlib import sha256
from pathlib import Path

REVISION = "042d3625d0c8e98a8b1bc1bcdc180190d254c092"
EXPECTED = {
    "reflexbench.jsonl": "0124bc27d9cdbea89a54927dad23a9dd0fc1de16a81fe080521ba030940e9c1a",
    "PUBLIC_ARTIFACT_MANIFEST.json": "4ad98f260b8ec604d9da029dfd97cdc03b7b21383086e1b9be917653b2812b36",
    "scoring/aggregate_scores.csv": "7014cd86313da36c9e513a7d132ec7b886fdd5898ae6260c3238021fd131e337",
    "audit/scenario_corpus_disjoint.json": "7807ff3882561fe2ea37b677e53ffdf09c3aed13cc6c990cb4714d7cb18014e8",
    "COUNTEREXAMPLE.md": "14bf5686a8c7642af4872eb18daaebe0bc9396503dd0081ba313b21f6d5c4248"
}

def check():
    failed = False
    for name, digest in EXPECTED.items():
        path = Path(name)
        if not path.is_file():
            result = "missing"
        else:
            data = path.read_bytes()
            if sha256(data).hexdigest() == digest:
                result = "exact"
            elif sha256(data.replace(b"\r\n", b"\n")).hexdigest() == digest:
                result = "line endings differ"
            else:
                result = "changed"
        print(result, name)
        failed |= result != "exact"
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(check())
