from llm_service import generate_text


def main():
    print("================================")
    print("       TEXT GENERATION APP")
    print("================================")

    system_prompt = (
        "You are a strict technical interviewer. "
        "Give concise and technically accurate answers."
    )

    while True:
        prompt = input("\nEnter your prompt (or type 'exit'): ")

        # Check exit condition
        if prompt.lower().strip() == "exit":
            print("Goodbye!")
            break

        # Validate prompt
        if not prompt.strip():
            print("Please enter a valid prompt.")
            continue

        # Get temperature
        try:
            temperature = float(input("Enter temperature (0.0 - 2.0): "))

        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        # Validate temperature
        if not 0.0 <= temperature <= 2.0:
            print("Temperature must be between 0.0 and 2.0.")
            continue

        print("\nGenerating response...")

        try:
            response = generate_text(
                prompt,
                system_prompt=system_prompt,
                temperature=temperature
            )

            print("\nAI Response:")
            print(response)

        except Exception as e:
            print("Something went wrong:", e)


if __name__ == "__main__":
    main()

   