# Bushfire Alert Australia

A student project that aims to predict bushfire risk in Australia and show it on a website that is easy to use.

> **Do not use this project for safety decisions.**
> It is not an official warning service, and its predictions may be wrong.
> In an emergency, call **000**. For official warnings, check your state or territory's emergency service.

## Why we are making this

We find current bushfire websites messy and hard to use. We want to make the information easier to understand.

## Status

We are just starting. There is no trained model, working website or alert system yet.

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

There is nothing to run yet. We will add steps here as we build each part.
