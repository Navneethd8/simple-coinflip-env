"""Minimal benchmark: guess a seeded coin flip outcome."""

from __future__ import annotations

import random
from typing import Any

from bench_common.env_sdk.base import BaseEnv, StepResult


class MyEnv(BaseEnv):
    def __init__(self) -> None:
        self._seed = 0
        self._answer = "heads"
        self._done = False

    def reset(self, seed: int | None = None, **params: Any) -> dict[str, Any]:
        del params
        self._seed = 0 if seed is None else int(seed)
        rng = random.Random(self._seed)
        self._answer = rng.choice(["heads", "tails"])
        self._done = False
        return {
            "task": "Guess the coin flip result.",
            "seed": self._seed,
            "instructions": "Reply with exactly one word: heads or tails.",
        }

    def step(self, action: Any) -> StepResult:
        if self._done:
            raise RuntimeError("Episode already completed. Call reset() before step().")

        guess = str(action).strip().lower()
        if guess not in {"heads", "tails"}:
            reward = -1.0
            correct = False
            reason = "invalid_guess"
        else:
            correct = guess == self._answer
            reward = 1.0 if correct else -1.0
            reason = "correct" if correct else "wrong_side"

        self._done = True
        return StepResult(
            observation={"result": self._answer},
            reward=reward,
            terminated=True,
            truncated=False,
            info={"correct": correct, "answer": self._answer, "reason": reason},
        )
