import re

from google import genai

client = genai.Client()  # reads the GEMINI_API_KEY environment variable


def ask(prompt):
    while True:
        answer = input(prompt).strip()
        if answer:
            return answer
        print("Please type something!")


def make_template(topic):
    interaction = client.interactions.create(
        model="gemini-3.8-flash",
        input=(
            f"Write a funny 3-sentence Mad Libs story about {topic}. "
            "Mark 5 blanks in square brackets, such as [noun] or [adjective]. "
            "Reply with the story only."
        ),
    )
    return interaction.output_text


def fill_blanks(template):
    return re.sub(r"\[(.+?)\]", lambda m: ask(f"Enter {m.group(1)}: "), template)


def main():
    while True:
        topic = ask("\nStory topic: ")
        try:
            story = fill_blanks(make_template(topic))
        except Exception as error:
            print("Could not make a story:", error)
            break

        print("\n" + story)
        with open("stories.txt", "a", encoding="utf-8") as file:
            file.write(story + "\n\n")

        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()