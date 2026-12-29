"""Check the public outcome against the sealed native PuzzleScript metrics."""
import math


def validate_metrics(final, instance):
    m = final["metrics"]
    if type(m["success"]) is not int or m["success"] not in (0, 1):
        raise ValueError("invalid native win")
    if final["success"] is not bool(m["success"]) or final["terminated"] != final["success"] or final["truncated"]:
        raise ValueError("inconsistent PuzzleJAX termination")
    if type(m["native_steps"]) is not int or not 0 <= m["native_steps"] <= final["steps"]:
        raise ValueError("invalid native step count")
    if type(m["native_restart"]) is not bool or type(m["native_score"]) is not int:
        raise ValueError("invalid native state")
    if type(m["native_return"]) not in (int, float) or not math.isclose(m["native_return"], final["return"], abs_tol=1e-8):
        raise ValueError("inconsistent native return")
