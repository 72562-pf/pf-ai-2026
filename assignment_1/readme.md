# Student Support Rule Engine

## Program Description
The Student Support Rule Engine is a command-line tool designed to validate student performance metrics (attendance percentage, assignment average, and missed submission count) and evaluate them using a deterministic, rule-based approach. The application categorizes students into one of three support levels and provides actionable advisory guidance for academic planning.

## Support-Priority Rules
Rules are evaluated sequentially in order of precedence:

1. **High Priority**: Evaluated if `Attendance < 60%` OR `Missed Submissions >= 4`.
   * *Advisory Message*: "Immediate academic support is recommended."
2. **Moderate Priority**: Evaluated if `Attendance < 75%` OR `Assignment Average < 60%` OR `Missed Submissions >= 2`.
   * *Advisory Message*: "Monitor progress and provide targeted guidance."
3. **Routine Monitoring**: Evaluated when no previous criteria are met.
   * *Advisory Message*: "Continue routine monitoring."

## File Descriptions
* `support_engine.py`: Main module containing input processing routines (`read_float`, `read_int`), deterministic classification logic (`classify_support`), message formatting (`format_message`), and the `main()` execution entry point.
* `test_support_engine.py`: Unit test script incorporating standard Python `assert` statements to verify core logic across normal, boundary, and extreme scenarios.
* `README.md`: System documentation providing execution instructions, rules, and system limitations.

## Execution and Testing Commands
Run all scripts from the repository root (`Programming-for-Al-2026/`) using `uv`:

* Run the Interactive Application:
  ```bash
  uv run python Assignment_01/support_engine.py