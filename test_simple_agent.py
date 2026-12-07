import contextlib
import io
import os
import tempfile
import unittest
from unittest.mock import patch

from simple_agent import SimpleAgent


class SimpleAgentTests(unittest.TestCase):
    def test_organize_file_reads_existing_file_and_warns_for_missing_file(self):
        agent = SimpleAgent("Test")
        with tempfile.TemporaryDirectory() as directory:
            os.mkdir(os.path.join(directory, "files"))
            with open(os.path.join(directory, "files", "example"), "w") as file:
                file.write("example content")

            old_directory = os.getcwd()
            try:
                os.chdir(directory)
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    self.assertTrue(agent.organize_file("example"))
                    self.assertFalse(agent.organize_file("missing"))
            finally:
                os.chdir(old_directory)

        self.assertIn("✅ Read file: example", output.getvalue())
        self.assertIn("⚠️ Warning: File not found: missing", output.getvalue())

    def test_plan_and_act_processes_tasks_in_order(self):
        agent = SimpleAgent("Test")
        output = io.StringIO()
        with patch.object(agent, "organize_file", return_value=False) as organize:
            with contextlib.redirect_stdout(output):
                result = agent.plan_and_act(["first", "second"])

        self.assertTrue(result)
        self.assertEqual(agent.takes, [])
        self.assertEqual([call.args for call in organize.call_args_list], [("first",), ("second",)])
        self.assertEqual(
            output.getvalue().splitlines(),
            ["🤖 Test is starting...", "   📝 Step: first", "   📝 Step: second"],
        )


if __name__ == "__main__":
    unittest.main()
