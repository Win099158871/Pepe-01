# PEPE-01 — Modular AI Worker

Experimental open-source foundation for human-supervised task delegation, reproducible experiments and evidence tracking. MIT licensed; Python standard library only.

## v0.1 experimental preview / Vista previa experimental

A minimal **local** worker demonstrates a fixed operation catalog, strict JSON task validation, explicit approval tied to task SHA-256, and create-only local receipts. Two synthetic operations demonstrate the extension pattern. No LLM, remote inbox, network, Git credentials, concurrent jobs, module sandbox, durable queue or automatic publishing is included in this preview.

## Quick start / Inicio rápido

Python 3.13.5 was tested on Linux. Clone or download this repository, then run from its root:

```sh
python -m unittest -v
python worker.py examples/task.json receipt.json
```

Review the displayed task and paste its SHA-256 when prompted. Use a new receipt filename for each run. No additional package installation is needed.

## Why / Por qué

AI-assisted projects often repeat investigations, lose evidence, or require excessive manual intervention. This project explores small, explicit tasks and verifiable receipts instead of unrestricted remote execution.

La propuesta busca reducir tareas repetitivas y conservar evidencia comprobable. Esta primera versión ejecuta únicamente ejemplos locales sintéticos; no es un agente autónomo ni un sistema de seguridad aislado.

## Architecture / Arquitectura

JSON task → validation → human approval → fixed local catalog → receipt.

See [method](METHOD.md), [test evidence](EVIDENCE.md) and [security limits](SECURITY.md). To extend the catalog, review and test local code before adding an operation; never accept executable code from a task. Hashes identify bytes, not authenticated authorship.

## Status / Estado

Source preview v0.1 experimental, tested locally on Linux. Windows, remote delegation, module integrity manifests, actual productivity gains, and independent reproduction remain unverified. No GitHub Release or package registry publication yet.

Keywords: AI worker, human-in-the-loop, task delegation, reproducible experiments, evidence tracking, context management, open source, automatización, trazabilidad, trabajador modular.
