"""Fresh numbers for a coin-flip experiment: effect = treated share - control share (pp)."""


def generate(rng):
    n = rng.choice([100, 200, 400, 500])
    control_pct = rng.randrange(10, 60, 5)
    effect_pp = rng.choice([-10, -5, 5, 10, 15, 20])
    treated_pct = control_pct + effect_pp
    return {
        "prompt_vars": {
            "n": n,
            "treated_owners": n * treated_pct // 100,
            "control_owners": n * control_pct // 100,
            "treated_pct": treated_pct,
            "control_pct": control_pct,
        },
        "answer": effect_pp,
    }


if __name__ == "__main__":
    import random
    for seed in range(5):
        out = generate(random.Random(seed))
        v = out["prompt_vars"]
        assert v["treated_owners"] * 100 == v["treated_pct"] * v["n"]
        assert v["treated_pct"] - v["control_pct"] == out["answer"]
        print(out)
