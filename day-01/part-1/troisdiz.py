from typing import List, Dict

from scipy.signal import freqs

from tool.runners.python import SubmissionPy


class TroisdizSubmission(SubmissionPy):
    def run(self, s: str):
        """
        :param s: input in string format
        :return: solution flag
        """
        items:List[str] = s.split("\n")
        freqs: Dict[int, int] = {}
        for item in items:
            item_int : int = int(item.strip())
            if item_int not in freqs:
                freqs[item_int] = 1
            else:
                freqs[item_int] = 1 + freqs[item_int]
        count_list = [(count, item) for item, count in freqs.items()]
        # print(count_list)
        count_list.sort(reverse=True)
        # print(count_list)
        big1 = count_list[0][1]
        big2 = count_list[1][1]
        big3 = count_list[2][1]
        # print(big1, big2, big3)
        return big1 * big2 * big3

def test_troisdiz():
    """
    Run `python -m pytest ./day-01/part-1/troisdiz.py` to test the submission.
    """
    assert (
        TroisdizSubmission().run(
            """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".strip()
        )
        == 186276
    )
