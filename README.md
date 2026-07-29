# Ark-Bench

Ark-Bench is a small, controlled, and didactic benchmark for evaluating coding
agents on software maintenance and evolution tasks.

The benchmark contains 10 independent Python tasks:

- 3 bug-fixing tasks
- 3 refactoring tasks
- 4 feature implementation tasks

All tasks use a procedural mini e-commerce domain, rely only on Python's
standard library and `pytest`, and avoid accidental complexity.

## Repository Structure

```text
ark-bench/
├── DESIGN.md
├── README.md
├── requirements.txt
└── tasks/
    ├── bugfix-01/
    ├── bugfix-02/
    ├── bugfix-03/
    ├── refactor-01/
    ├── refactor-02/
    ├── refactor-03/
    ├── feature-01/
    ├── feature-02/
    ├── feature-03/
    └── feature-04/
```

Each task contains:

```text
task-id/
├── prompt.txt
├── metadata.json
├── conftest.py
├── src/
├── tests/
└── evaluation/
```

`tests/` contains public tests. `evaluation/` contains hidden behavioral tests
and, for refactoring tasks, structural checks. An agent should receive only
`prompt.txt`, `src/`, and `tests/`.

## Running a Task

From a task directory:

```bash
pytest -q tests
```

To run the complete evaluation:

```bash
pytest -q tests evaluation
```

Bug-fixing and feature tasks intentionally fail before a correct solution is
implemented. Refactoring tasks initially pass their behavioral tests but fail
their structural checks.

## Design Principle

Ark-Bench evaluates whether an agent can locate, understand, modify, and
validate small codebases. Difficulty should come from the maintenance task,
not from obscure code, infrastructure, or complicated business rules.
