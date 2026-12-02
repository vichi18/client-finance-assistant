import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

MODEL = os.getenv("CLAUDE_MODEL")
print("MODEL:", MODEL)
print("TYPE:", type(MODEL))

def analyse_client(context):
    message = client.messages.create(
        model=MODEL,
        max_tokens=6000,
        thinking={"type": "between_tools"},
        system="""
Du bist ein Assistent für ein Schweizer Treuhandunternehmen.

Analysiere ausschliesslich die bereitgestellten Informationen.

Erstelle eine kurze Mandantenanalyse mit maximal 300 Wörtern.

Struktur:
1. Aktuelle Situation
2. Auffälligkeiten und Risiken
3. Offene Aufgaben
4. Priorisierte nächste Schritte

Wichtig:
- Erfinde keine Informationen.
- Verwende die bereitgestellten Werte.
- Gib keine verbindliche Steuer- oder Rechtsberatung.
- Beende die Antwort vollständig.
""",
        messages=[
            {
                "role": "user",
                "content": f"""
Analysiere folgenden Mandantenkontext:

{context}
"""
            }
        ],
    )

    print("STOP REASON:", message.stop_reason)
    print("USAGE:", message.usage)
    print("CONTENT TYPES:", [block.type for block in message.content])

    text_parts = []

    for block in message.content:
        if getattr(block, "type", None) == "text":
            text = getattr(block, "text", None)

            if text:
                text_parts.append(text)

    return "\n".join(text_parts)


if __name__ == "__main__":
    from analysis.context_builder import build_client_context

    context = build_client_context()
    result = analyse_client(context)

    print(result)