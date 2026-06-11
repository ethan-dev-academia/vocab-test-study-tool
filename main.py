import random
import re

def parse_vocab_file(filepath):
    words = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or ":" not in line:
                continue

            # Format: word: definition
            word, definition = line.split(":", 1)
            word = word.strip()

            # Ignore malformed entries
            if not word or not definition.strip():
                continue

            words.append((word, definition.strip()))
    return words


def generate_mcq_test(input_file, output_file="vocab_test.txt"):
    vocab = parse_vocab_file(input_file)

    if len(vocab) < 4:
        raise ValueError("Need at least 4 vocabulary words to create MCQs.")

    questions = []
    answer_key = []

    for i, (word, correct_def) in enumerate(vocab, start=1):
        other_defs = [d for w, d in vocab if w != word]
        distractors = random.sample(other_defs, 3)

        choices = distractors + [correct_def]
        random.shuffle(choices)

        correct_letter = "ABCD"[choices.index(correct_def)]

        questions.append(f"{i}. What is the definition of '{word}'?\n")
        for letter, choice in zip("ABCD", choices):
            questions.append(f"   {letter}. {choice}\n")
        questions.append("\n")

        answer_key.append(f"{i}. {correct_letter}")

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("VOCABULARY MULTIPLE-CHOICE TEST\n")
        f.write("=" * 40 + "\n\n")
        f.writelines(questions)

        f.write("\n\nANSWER KEY\n")
        f.write("=" * 40 + "\n")
        f.write("\n".join(answer_key))

    print(f"Test created: {output_file}")
    print(f"Total questions: {len(vocab)}")


if __name__ == "__main__":
    # Example:
    # generate_mcq_test("Pasted text.txt", "printed_vocab_test.txt")

    import sys

    if len(sys.argv) < 2:
        print("Usage: python vocab_test_generator.py <input_file> [output_file]")
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else "vocab_test.txt"
        generate_mcq_test(input_file, output_file)
