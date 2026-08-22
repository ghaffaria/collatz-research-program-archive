"""Dependency-free audit harness for this sealed, scratch-only review.

Discovers and calls zero-argument ``test_*`` functions in the pinned
Tuliomarchetto repository.  It is deliberately not a pytest replacement;
the audit first established that the repository's 104 tests are all
zero-fixture functions.
"""

from __future__ import annotations

import importlib.util
import inspect
import os
from pathlib import Path
import sys
import traceback


REPOSITORY = Path(
    "/private/tmp/collatz-literature-refresh.tC8558/tuliomarchetto-collatz"
)


def main() -> int:
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.path.insert(0, str(REPOSITORY))
    tests = []
    for path in sorted((REPOSITORY / "tests").glob("test_*.py")):
        module_name = f"sealed_audit_{path.stem}"
        spec = importlib.util.spec_from_file_location(module_name, path)
        if spec is None or spec.loader is None:
            raise RuntimeError(f"cannot load {path}")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for name, obj in inspect.getmembers(module, inspect.isfunction):
            if name.startswith("test_"):
                signature = inspect.signature(obj)
                if signature.parameters:
                    raise RuntimeError(f"fixture-dependent test: {path}:{name}{signature}")
                tests.append((path.name, name, obj))

    failures = []
    for filename, name, test in tests:
        try:
            test()
        except BaseException as exc:  # audit records every test failure
            failures.append((filename, name, repr(exc), traceback.format_exc()))

    print(f"AUDIT_TESTS_DISCOVERED={len(tests)}")
    print(f"AUDIT_TESTS_PASSED={len(tests) - len(failures)}")
    print(f"AUDIT_TESTS_FAILED={len(failures)}")
    for filename, name, exc, trace in failures:
        print(f"FAIL {filename}:{name}: {exc}")
        print(trace)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
