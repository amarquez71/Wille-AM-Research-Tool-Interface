from bertopic.representation import OpenAI
from contextlib import redirect_stdout
import time
import os
import openai


def add_openai_logging(client, dataset):

    original_create = client.chat.completions.create

    def logged_create(**kwargs):

        with open(f"datasets/{dataset}/llm_query_log.txt", "a", encoding="utf-8") as log_file:
            with redirect_stdout(log_file):

                print("\n" + "=" * 90)
                print("PETICIÓN A QWEN3")
                print("=" * 90)

                print("Modelo:", kwargs.get("model"))

                for msg in kwargs.get("messages", []):
                    print(f"\n[{msg['role'].upper()}]")
                    print(msg["content"])

                print("\nEnviando petición...")

                start = time.time()

                try:
                    response = original_create(**kwargs)

                    elapsed = time.time() - start
                    message = response.choices[0].message

                    print("\n" + "=" * 90)
                    print("RESPUESTA DE QWEN3")
                    print("=" * 90)

                    print("CONTENIDO:", repr(message.content))
                    print("RAZONAMIENTO:", repr(
                        getattr(message, "reasoning", None)))

                    print(
                        "TOKENS GENERADOS:",
                        response.usage.completion_tokens
                    )

                    print(
                        "TOKENS DE ENTRADA:",
                        response.usage.prompt_tokens
                    )

                    print(
                        "TOTAL TOKENS:",
                        response.usage.total_tokens
                    )

                    print(
                        "FINISH REASON:",
                        response.choices[0].finish_reason
                    )

                    print("TIEMPO:", round(elapsed, 2), "segundos")

                    print("=" * 90 + "\n")

                    return response

                except Exception as e:
                    print("\nERROR:", repr(e))
                    raise

    client.chat.completions.create = logged_create

    return client


def configure_representation_model(
    dataset: str,
    model_name: str = "qwen3:8b",
    base_url: str = "http://localhost:11434/v1",
    nr_docs: int = 7,
    doc_length: int = 250,
) -> OpenAI:

    open(f"datasets/{dataset}/llm_query_log.txt",
         "w", encoding="utf-8").close()

    client = openai.OpenAI(
        base_url=base_url,
        api_key="ollama",
    )

    client = add_openai_logging(client, dataset)

    prompt = """

    I have a topic containing these documents:
    [DOCUMENTS]

    And these keywords:
    [KEYWORDS]

    Extract a topic label that could sums up the documents and keywords and would cause on the reader either a positive or negative reaction towards the most prominent person or people in the documents and keywords.

    Return ONLY the following format:
    topic: <topic label>
    """

    return OpenAI(
        client=client,
        model=model_name,
        prompt=prompt,
        nr_docs=nr_docs,
        doc_length=doc_length,
        tokenizer="whitespace",
        generator_kwargs={
            "temperature": 0,
            "stop": "<<<FIN_ETIQUETA>>>",
        },
    )
