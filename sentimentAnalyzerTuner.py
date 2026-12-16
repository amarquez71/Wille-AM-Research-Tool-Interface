import re
from openai import OpenAI
from contextlib import redirect_stdout
import pandas as pd
import nltk.sentiment
import time


def define_client():
    client = OpenAI(
        base_url="http://localhost:11434/v1/",
        api_key="ollama",
    )
    return client


def add_openai_logging(client, dataset):

    original_create = client.chat.completions.create

    def logged_create(**kwargs):

        with open(f"datasets/{dataset}/llm_reformulating_log.txt", "a", encoding="utf-8") as log_file:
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


def evaluarTemas(dataset, minimun):
    nltk.download('vader_lexicon')
    analyzer = nltk.sentiment.SentimentIntensityAnalyzer()
    topics = pd.read_csv(f"datasets/{dataset}/topics.csv", sep=",")
    topicsList = topics["Name"].tolist()
    scores = []

    for t in topicsList:
        scores.append(analyzer.polarity_scores(t)["compound"])

    topics["SentimentScore"] = scores
    n_topics = topics["SentimentScore"].count()
    n_posTopics = (topics["SentimentScore"] >= minimun).sum()
    n_negTopics = (topics["SentimentScore"] <= (minimun*-1)).sum()
    n_neuTopics = int(topics["SentimentScore"].between(
        -minimun, minimun, inclusive="neither").sum())
    media = topics["SentimentScore"].mean()
    n_minimun = n_posTopics + n_negTopics
    topics.to_csv(f"datasets/{dataset}/topics.csv",
                  sep=",", mode="w", index=False)

    return n_topics, n_negTopics, n_posTopics, n_neuTopics, media, n_minimun


def mejorarTemas(dataset, minimun, eliminar):
    client = define_client()
    client = add_openai_logging(client, dataset)
    analyzer = nltk.sentiment.SentimentIntensityAnalyzer()
    ruta = f"datasets/{dataset}/topics.csv"
    df = pd.read_csv(ruta, sep=",")

    # Guardamos el original por si quieres compararlo después
    if "OriginalName" not in df.columns:
        df["OriginalName"] = df["Name"]

    for i, row in df.iterrows():
        t, s = row["Name"], row["SentimentScore"]

        # Si ya supera el umbral, se salta
        if abs(s) >= minimun:
            continue

        user_prompt = (
            f"Given the following argument: {t}, and knowing that it was evaluated "
            f"with a compound sentiment score of {s}, reformulate the argument so that "
            f"the next time it is revaluated its score is either over {minimun} or "
            f"under -{minimun}. You may exaggerate, use satire, and similar stuff, but "
            f"do not change the original meaning/idea of the argument."
        )

        response = client.chat.completions.create(
            model="qwen3:8b",
            messages=[
                {
                    "role": "system",
                    "content": "You are tasked with reformulating arguments presented to you so that they may improve their compound sentiment score, whilst mantaining the true meaning/idea behind the argument. Your output must only be the reformulated argument, in plain text without "" or ''."
                },
                {"role": "user", "content": user_prompt}
            ]
        )

        new_argument = response.choices[0].message.content
        new_argument = re.sub(r"<think>.*?</think>", "",
                              new_argument, flags=re.DOTALL).strip()
        new_score = analyzer.polarity_scores(new_argument)["compound"]

        # Solo se sustituye si el resultado es mejor que el original
        if abs(new_score) > abs(s):
            df.at[i, "Name"] = new_argument
            df.at[i, "SentimentScore"] = new_score

    df.to_csv(f"datasets/{dataset}/topics_mejorados.csv", sep=",", index=False)
    n_topics = df["SentimentScore"].count()
    n_posTopics = (df["SentimentScore"] >= minimun).sum()
    n_negTopics = (df["SentimentScore"] <= (minimun*-1)).sum()
    n_neuTopics = int(df["SentimentScore"].between(
        -minimun, minimun, inclusive="neither").sum())
    media = df["SentimentScore"].mean()
    n_minimun = n_posTopics + n_negTopics

    return n_topics, n_negTopics, n_posTopics, n_neuTopics, media, n_minimun
