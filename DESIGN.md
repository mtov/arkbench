# Ark-Bench Design and Task Specification

## Objective

Ark-Bench is a small, controlled, and educational benchmark for evaluating
coding agents on software maintenance and evolution tasks.

Its goal is not to reproduce the complexity of large repositories, but to
evaluate fundamental capabilities:

- locating relevant code;
- understanding a small codebase;
- fixing defects;
- performing refactorings;
- implementing features;
- updating tests;
- validating changes.

Task difficulty should arise from these activities rather than from confusing
code, extensive business rules, or complex infrastructure.

## Principle of Didactic Simplicity

All Ark-Bench code should be simple, readable, and easy to understand.

The benchmark follows these guidelines:

- short functions;
- clearly defined responsibilities;
- descriptive names;
- straightforward control flow;
- few levels of nesting;
- simple data structures;
- small modules;
- explicit dependencies;
- limited business rules;
- short and readable tests;
- no unnecessary abstractions;
- no intentionally obscure code.

The benchmark does not use databases, network access, external services,
concurrency, asynchronous programming, metaprogramming, inheritance, web
frameworks, sophisticated configuration, performance optimizations, or
advanced algorithms.

All code is written in Python and uses only the standard library and `pytest`.

## Domain

The benchmark uses a procedural mini e-commerce system. Products, customers,
items, and orders are represented with simple Python dictionaries.

## Composition

Ark-Bench contains 10 tasks:

| ID | Category | Task | Complexity |
|---|---|---|---|
| `bugfix-01` | Bug fix | Fix catalog pagination | Low-medium |
| `bugfix-02` | Bug fix | Validate empty orders | Low-medium |
| `bugfix-03` | Bug fix | Fix discount threshold | Low-medium |
| `refactor-01` | Refactoring | Extract subtotal calculation | Medium |
| `refactor-02` | Refactoring | Move formatting function | Low-medium |
| `refactor-03` | Refactoring | Rename public function | Low-medium |
| `feature-01` | Feature | Filter by price range | Low-medium |
| `feature-02` | Feature | Sort by price | Low-medium |
| `feature-03` | Feature | Export orders as CSV | Medium |
| `feature-04` | Feature | Group sales by category | Medium |

## Avoiding Accidental Complexity

A task should satisfy the following criteria:

1. The domain can be understood within a few minutes.
2. The main rule fits in one paragraph.
3. The prompt describes only one central change.
4. The expected solution requires no specialized knowledge.
5. The code contains no unnecessary abstractions.
6. Tests do not hide essential rules.
7. Hidden cases are natural variations of the specification.
8. The task requires no guessing of undocumented conventions.
9. Most functions fit entirely on the screen.
10. Names clearly communicate responsibilities.
11. The task can be solved without external access.
12. Correctness can be verified objectively.
