from tool.runners.python import SubmissionPy

def tokenAt(i: int) -> str:
    pattern = "roygbv"  # type: ignore[SpellCheckingInspection]
    result = pattern[i%len(pattern)]
    # print(f"    tokenAt({i}) = {result}")
    return result



class TroisdizSubmission(SubmissionPy):
    def run(self, s: str):
        """
        :param s: input in string format
        :return: solution flag
        """

        i: int = 1
        total: int = 0
        for nextTarget in s:
            # print(f"next target: {nextTarget}")
            d: int = 1
            while tokenAt(i) != nextTarget:
                i += 1
                d += 1
            i = i + 1
            # print(f"d = {d}")
            total += d
        return total

def test_troisdiz():
    """
    Run `python -m pytest ./day-02/part-1/troisdiz.py` to test the submission.
    """
    assert (
        TroisdizSubmission().run(
            """obbvb""".strip()
        )
        == 16
    )
def test_troisdiz2():
    """
    Run `python -m pytest ./day-02/part-1/troisdiz.py` to test the submission.
    """
    assert (
        TroisdizSubmission().run(
            """roygbv""".strip()
        )
        == 11
    )
