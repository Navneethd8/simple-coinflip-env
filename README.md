# Simple Coinflip

Minimal BenchAnything environment with one decision per episode.

## Local run

```bash
pip install swecc-mesocosm
python adapter.py
mesocosm run local --episodes 3 --manifest benchanything.json
```

## Submit

```bash
mesocosm env submit --name "Simple Coinflip" --github-url https://github.com/Navneethd8/ipl-scorecard-reasoning-env.git
```
