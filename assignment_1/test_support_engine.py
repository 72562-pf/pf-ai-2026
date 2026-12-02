from support_engine import classify_support, format_message


def run_tests():
    # Test 1: Below attendance boundary (High priority)
    assert classify_support(59.9, 90.0, 0) == "High priority"

    # Test 2: High missed boundary (High priority)
    assert classify_support(60.0, 90.0, 4) == "High priority"

    # Test 3: Below attendance boundary for moderate (Moderate priority)
    assert classify_support(74.9, 90.0, 0) == "Moderate priority"

    # Test 4: Below average boundary (Moderate priority)
    assert classify_support(75.0, 59.9, 0) == "Moderate priority"

    # Test 5: Moderate missed boundary (Moderate priority)
    assert classify_support(90.0, 90.0, 2) == "Moderate priority"

    # Test 6: Minimum routine values (Routine monitoring)
    assert classify_support(75.0, 60.0, 1) == "Routine monitoring"

    # Test 7: Maximum valid values (Routine monitoring)
    assert classify_support(100.0, 100.0, 0) == "Routine monitoring"

    # Message Formatting assertions
    assert (
        format_message("High priority") == "Immediate academic support is recommended."
    )
    assert (
        format_message("Moderate priority")
        == "Monitor progress and provide targeted guidance."
    )
    assert format_message("Routine monitoring") == "Continue routine monitoring."

    print("All tests passed.")


if __name__ == "__main__":
    run_tests()
