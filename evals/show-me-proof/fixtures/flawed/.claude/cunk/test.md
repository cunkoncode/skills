# Tests

- Runner: Python stdlib `unittest`. Run all: `PYTHONPATH=src python3 -m unittest discover -s tests -t .`
- Unit tests: `tests/test_<module>.py`, written by whoever writes the code.
- Component tests: `tests/component/`, drive one module through its public interface with in-memory fakes.
- End-to-end tests: not used yet (the CLI is a stub).
