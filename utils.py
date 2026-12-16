from pathlib import Path
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
import json
import re
from umap import UMAP
import numpy as np


def load_json(archivo):
    try:
        with open("config/" + archivo, encoding="utf-8") as file:
            dictionary = json.load(file)
    except FileNotFoundError:
        print(f'Error: No se encuentra el archivo "{archivo}"')
        return None
    except OSError:
        print(f'Error: No se pudo abrir el archivo "{archivo}"')
        return None
    return dictionary


def numerical_answer_manager(upperBound):

    complete = False
    print()

    while (complete == False):
        try:
            option = int(input())
            while (option < 1 or option > upperBound):
                print(
                    f"Error: Selecciona una de las opciones entre 1 y {upperBound}")
                option = int(input())
            complete = True
        except ValueError:
            print("Error: La entrada ha de ser un valor numérico entero.")

    print()
    return option


def comprobador_archivo(archivo: str):
    ruta = Path(archivo)
    while (not ruta.exists()):
        print(
            "El archivo no se encuentra, por favor introdúcelo en la carpteta correspondiente y pulsa 1 para continuar.")
        numerical_answer_manager(1)
    while (not ruta.is_file()):
        print(
            'El archivo ha de ser un fichero, corrígelo y pulsa 1 para continuar.')
        numerical_answer_manager(1)
    print("Archivo localizado exitosamente.")


class Element:
    def __init__(self, valor: str) -> None:
        self.valor = valor
        self.padre = self


class UnionFind:

    def __init__(self) -> None:
        self.elementos: dict[str, Element] = {}

    def make_set(self, valor: str) -> Element:
        if valor not in self.elementos:
            self.elementos[valor] = Element(valor)
        return self.elementos[valor]

    def find(self, elemento: Element) -> Element:
        raiz = elemento
        while raiz.padre is not raiz:
            raiz = raiz.padre
        while elemento.padre is not raiz:          # compresión de caminos
            elemento.padre, elemento = raiz, elemento.padre
        return raiz

    def union(self, elementoA: Element, elementoB: Element) -> None:
        repA = self.find(elementoA)
        repB = self.find(elementoB)
        if repA is not repB:
            repB.padre = repA

    def grupos(self) -> dict[str, list[str]]:
        resultado: dict[str, list[str]] = {}
        for valor, elem in self.elementos.items():
            raiz = self.find(elem)
            resultado.setdefault(raiz.valor, []).append(valor)
        return resultado


def anonymize(texts, engine):

    analyzer = AnalyzerEngine(nlp_engine=engine,
                              supported_languages=["en"])
    anonymizer = AnonymizerEngine()

    anonymized_texts = []

    for text in texts:

        results = analyzer.analyze(
            text=text,
            language="en"
        )
        anonymized = anonymizer.anonymize(
            text=text,
            analyzer_results=results
        )
        anonymized_texts.append(anonymized.text)

    return anonymized_texts


def remove_anonymized_tags(text):
    return re.sub(
        r'\<(PERSON|LOCATION|ORGANIZATION|DATE_TIME)\>',
        '',
        text
    ).strip()


def reduced_visualization_embeddings(embeddings):
    # Reducir los embeddings a 2 dimensiones
    visualization_umap = UMAP(
        n_neighbors=15,
        n_components=2,
        min_dist=0.1,
        metric="cosine",
        random_state=42
    )

    return visualization_umap.fit_transform(embeddings)
