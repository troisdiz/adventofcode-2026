from platform import system

from mpmath.libmp.backend import xrange
from pytest import fail

from tool.runners.python import SubmissionPy

pattern = "roygbv"  # type: ignore[SpellCheckingInspection]
pattern2 = pattern + pattern

def tokenAt(i: int) -> str:
    result = pattern[i%len(pattern)]
    return result

def furthestTarget(s: str) -> str:
    first_pos = pattern2.index(s)
    return pattern2[first_pos+6:first_pos:-1]

class TroisdizSubmission(SubmissionPy):
    def run(self, s: str):
        """
        :param s: input in string format
        :return: solution flag
        """

        target_counts: dict[str, int] = {}
        target_count: int = 0

        for target in s:
            target_count += 1
            if target in target_counts:
                target_counts[target] += 1
            else:
                target_counts[target] = 1

        i: int = 1
        total: int = 0
        for idx in xrange(0, target_count):
            current_pos = tokenAt(i-1)
            next_targets: str = furthestTarget(current_pos)
            selected_target: str = ""
            for nextTarget in next_targets:
                if nextTarget in target_counts:
                    if target_counts[nextTarget] > 0:
                        target_counts[nextTarget] -= 1
                        selected_target = nextTarget
                        break
            if selected_target == "":
                print(f"Error: no remaining targets!")

            d: int = 1
            while tokenAt(i) != selected_target:
                i += 1
                d += 1
            i = i + 1
            total += d

        return total

def test_troisdiz():
    """
    Run `python -m pytest ./day-02/part-2/troisdiz.py` to test the submission.
    """
    assert (
        TroisdizSubmission().run(
            """rybryb""".strip()
        )
        == 32
    )

def test_troisdiz2():
    """
    Run `python -m pytest ./day-02/part-2/troisdiz.py` to test the submission.
    """
    assert (
        TroisdizSubmission().run(
            """vrvbvg""".strip()
        )
        == 33
    )
