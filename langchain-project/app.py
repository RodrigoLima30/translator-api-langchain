from __future__ import annotations

import sys

from services.chatbot import ChatbotService


def select_option(prompt: str, options: dict[str, str]) -> str:
    """Mostra opções numeradas e retorna o valor escolhido."""
    while True:
        print(prompt)
        for number, label in options.items():
            print(f"{number} - {label}")

        choice = input("Escolha uma opção: ").strip()
        if choice in options:
            return options[choice]

        print("Opção inválida. Tente novamente.\n")


def run_interactive_mode(service: ChatbotService) -> None:
    """Executa o modo interativo no terminal."""
    print("\n=== Tradutor com LangChain + OpenAI ===")
    print("Digite 'sair' a qualquer momento para encerrar.\n")

    while True:
        text = input("Digite o texto:\n").strip()
        if text.lower() in {"sair", "exit", "quit"}:
            print("Encerrando...")
            break

        language = select_option(
            "Idiomas disponíveis:",
            {
                "1": "Inglês",
                "2": "Espanhol",
                "3": "Francês",
                "4": "Alemão",
                "5": "Português",
            },
        )
        tone = select_option(
            "Tons disponíveis:",
            {
                "1": "formal",
                "2": "casual",
                "3": "neutro",
            },
        )

        try:
            result = service.translate(text=text, language=language, tone=tone)
            print("\nResultado:")
            print(result)
        except Exception as exc:  # noqa: BLE001
            print(f"\nErro ao processar a tradução: {exc}\n")


def run_demo(service: ChatbotService) -> None:
    """Demonstra .invoke(), .stream() e .batch() no terminal."""
    print("\n=== Demonstração de métodos da Chain ===")

    sample = {
        "text": "Olá mundo",
        "language": "Inglês",
        "tone": "formal",
    }

    print("\n1) Uso com .invoke()")
    print(service.translate(**sample))

    print("\n2) Uso com .stream()")
    for chunk in service.stream_translation(**sample):
        print(chunk, end="")
    print("\n")

    print("3) Uso com .batch()")
    batch_inputs = [
        {"text": "Bom dia", "language": "Inglês", "tone": "casual"},
        {"text": "Obrigado pela ajuda", "language": "Francês", "tone": "formal"},
    ]
    for response in service.batch_translate(batch_inputs):
        print(f"- {response}")


def main() -> None:
    """Ponto de entrada do projeto."""
    try:
        service = ChatbotService()
    except ValueError as exc:
        print(f"Erro: {exc}")
        print("Crie um arquivo .env com OPENAI_API_KEY=seu_valor")
        sys.exit(1)

    if "--demo" in sys.argv:
        run_demo(service)
    else:
        run_interactive_mode(service)


if __name__ == "__main__":
    main()
