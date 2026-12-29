"""Run the exact scientific checks against committed reference outputs."""

import argparse
import json
from pathlib import Path

import verify_distribution
import verify_routing_menu
import verify_switching
import verify_leakage


EXPECTED = Path(__file__).resolve().parent / "expected"
CHECKS = (verify_distribution, verify_switching, verify_routing_menu, verify_leakage)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep scientific assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true", help="write reviewed expected JSON outputs")
    args = parser.parse_args()

    outcomes = []
    for check in CHECKS:
        result = check.check()
        name = check.__name__
        if result.get("all_checks_passed") is not True:
            raise AssertionError(f"{name} did not certify its finite checks")
        reference = EXPECTED / f"{name}.json"
        if args.record:
            EXPECTED.mkdir(exist_ok=True)
            reference.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf8")
        else:
            expected = json.loads(reference.read_text(encoding="utf8"))
            if expected != result:
                raise AssertionError(f"{name} differs from its committed output")
        outcomes.append({"check": name, "passed": True, "reference": "recorded" if args.record else "matched"})
    print(json.dumps({"all_checks_passed": True, "checks": outcomes}, indent=2))


if __name__ == "__main__":
    main()
