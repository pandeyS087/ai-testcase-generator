def generate_test_cases(feature):
    test_cases = []

    # Basic test cases
    test_cases.append(f"Verify {feature} works with valid inputs")
    test_cases.append(f"Verify {feature} fails with invalid inputs")
    test_cases.append(f"Verify {feature} handles empty fields")
    
    # Edge cases
    test_cases.append(f"Verify {feature} with boundary values")
    test_cases.append(f"Verify {feature} with special characters")
    
    # Negative cases
    test_cases.append(f"Verify error message for incorrect input in {feature}")
    test_cases.append(f"Verify system behavior when fields are left blank in {feature}")

    return test_cases


if __name__ == "__main__":
    feature = input("Enter feature description: ")

    print("\nGenerated Test Cases:\n")

    test_cases = generate_test_cases(feature)

    for i, tc in enumerate(test_cases, 1):
        print(f"{i}. {tc}")