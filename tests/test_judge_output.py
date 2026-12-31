import contextlib
import io
import json
import unittest

from evaluate import compute_summary, parse_judge_output, print_summary


class JudgeOutputTests(unittest.TestCase):
    def test_valid_integer_scores_in_plain_and_wrapped_json(self):
        for score in range(3):
            payload = json.dumps({
                "score": score, "reasoning": "Check {the block}.",
                "thinking": "Inspect the condition."
            })
            for raw in (payload, "Here is my score:\n```json\n" + payload + "\n```"):
                with self.subTest(score=score, raw=raw):
                    parsed = parse_judge_output(raw)
                    self.assertEqual(parsed, (score, "Check {the block}.", "Inspect the condition."))
                    self.assertIs(type(parsed[0]), int)

    def test_invalid_score_values_do_not_become_rubric_points(self):
        for token in ("20", "10", "2e1", "1.5", "0.3", "true", "false",
                      "2.0", "-1", "3", '"2"', "null"):
            for prefix, suffix in (("", ""), ("Result:\n```json\n", "\n```"),
                                   ("", ', "reasoning": "unfinished')):
                raw = prefix + '{"score": ' + token + (suffix if suffix.startswith(',') else '}' + suffix)
                with self.subTest(raw=raw):
                    self.assertIsNone(parse_judge_output(raw)[0])

    def test_malformed_other_fields_can_still_recover_exact_score(self):
        self.assertEqual(parse_judge_output('{"score": 2, "reasoning": "unfinished')[0], 2)

    def test_all_failed_judge_scores_print_as_unavailable(self):
        score, reason, thinking = parse_judge_output('{"score": 20}')
        summary = compute_summary("response", 1, "judge", [{
            "id": "EX1", "question_type": "debugging", "bug_category": "synthetic",
            "criteria": [{"criterion": "accuracy", "score": score, "max_points": 2}],
        }])
        self.assertEqual(summary["overall"]["max_possible"], 0)
        self.assertIsNone(summary["overall"]["percent"])
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            print_summary(summary)
        self.assertIn("n/a", output.getvalue())


if __name__ == "__main__":
    unittest.main()
