# Bushfire Alert Australia

A student project that aims to predict bushfire risk in Australia and show it on a website that is easy to use.

> **Do not use this project for safety decisions.**
> It is not an official warning service, and its predictions may be wrong.
> In an emergency, call **000**. For official warnings, check your state or territory's emergency service.

## Why we are making this

We find current bushfire websites messy and hard to use. We want to make the information easier to understand.

## Status

We are just starting. There is a placeholder web page, but no trained model or alert system yet.

## Plan

1. **Data:** collect past fire and weather data.
2. **Model:** train a model to estimate bushfire risk, then test how often it is wrong.
3. **Website:** show the results in a simple, clear design.
4. **Alerts:** let people sign up, but only after the model has been tested carefully.

We still need to choose the exact prediction, the area it covers and the data sources.

## Folders

| Folder | What it is for |
| --- | --- |
| `data/` | Fire and weather data (data files stay off GitHub) |
| `notebooks/` | Experiments |
| `ml/` | Code that trains and tests the model |
| `backend/` | Sends predictions to the website and alerts to users |
| `frontend/` | The website, using React |
| `docs/` | Plans and notes |

## Getting started

```
git clone https://github.com/Yukino602/Bushfire-alert.git
cd Bushfire-alert
```

You need **Node 22** and **Python 3.14**.

### Website

```
cd frontend
npm ci
npm run dev
```

Open the link it prints. You will see a placeholder page.

To check the website code:

```
npm run format:check
npm run typecheck
npm run build
```

### Python

Run these from the main project folder in PowerShell:

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\python -m ruff check .
.venv\Scripts\python -m ruff format --check .
.venv\Scripts\python -m pytest
```

On Mac or Linux, use `.venv/bin/python` instead.

## Automatic checks

To fix website formatting, run `npm run format` in `frontend`. To fix Python formatting, run `.venv\Scripts\python -m ruff format .` in the main folder.

GitHub runs these checks on every push and pull request. It also checks packages for known security problems. CodeQL scans pull requests and `main` for unsafe code. Both security checks also run every week.

The steps are in `.github/workflows/`.

See [CONTRIBUTING.md](CONTRIBUTING.md) for how we work together.
