"""Validate providers.json and rewrite the table in README.md. `--check` fails if README is stale."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLS = [("browser_hour", "Per browser-hour"), ("residential_proxy", "Residential proxy"),
        ("stealth_captcha_no_paid_plan", "Stealth + CAPTCHA, no paid plan"), ("subscription", "Subscription needed"),
        ("hipaa_baa", "HIPAA BAA"), ("self_host", "Self-host")]


def validate(data):
    names = [p["name"] for p in data["providers"]]
    assert names == sorted(names, key=str.lower), "keep providers in alphabetical order"
    for p in data["providers"]:
        for key, _ in COLS:
            assert p.get(key, "").strip(), f"{p['name']}: {key} is empty"
            assert "—" not in p[key] and "|" not in p[key], f"{p['name']}: no em dashes or pipes in {key}"
        assert p.get("sources") and all(u.startswith("https://") for u in p["sources"]), f"{p['name']}: needs https sources"
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.get("checked", "")), f"{p['name']}: checked must be YYYY-MM-DD"


def table(data):
    rows = ["| Provider | " + " | ".join(h for _, h in COLS) + " | Sources | Checked |",
            "|---" * (len(COLS) + 3) + "|"]
    for p in data["providers"]:
        src = " ".join(f"[{i + 1}]({u})" for i, u in enumerate(p["sources"]))
        rows.append(f"| [{p['name']}]({p['website']}) | " + " | ".join(p[k] for k, _ in COLS) + f" | {src} | {p['checked']} |")
    return "\n".join(rows)


def main():
    data = json.loads((ROOT / "providers.json").read_text())
    validate(data)
    readme = (ROOT / "README.md").read_text()
    new = re.sub(r"(<!-- table:start -->\n).*?(<!-- table:end -->)", lambda m: m.group(1) + table(data) + "\n" + m.group(2), readme, flags=re.S)
    if "--check" in sys.argv:
        if new != readme:
            sys.exit("README.md table is stale: run python3 scripts/render.py")
        print(f"OK: {len(data['providers'])} providers, README in sync")
    else:
        (ROOT / "README.md").write_text(new)


if __name__ == "__main__":
    main()
