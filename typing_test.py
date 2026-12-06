"""Typing Speed Test — by Shabd Vyas."""
import random, time

SENTENCES = [
    "the quick brown fox jumps over the lazy dog",
    "python is a powerful programming language",
    "artificial intelligence is changing the world",
    "practice makes a person perfect in coding",
]

def test():
    sentence = random.choice(SENTENCES)
    print("Type this sentence:\n", sentence)
    input("Press Enter to start...")
    start = time.time()
    typed = input()
    elapsed = time.time() - start
    words = len(sentence.split())
    wpm = words / (elapsed / 60)
    correct = sum(1 for a, b in zip(typed, sentence) if a == b)
    accuracy = correct / len(sentence) * 100
    print(f"Speed: {wpm:.0f} WPM | Accuracy: {accuracy:.0f}%")

if __name__ == "__main__":
    test()
