import pandas as pd
from umap import UMAP
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from hdbscan import HDBSCAN
from utils import load_json, anonymize, remove_anonymized_tags, reduced_visualization_embeddings
from sentence_transformers import SentenceTransformer
from bertopic import BERTopic
from bertopic.dimensionality import BaseDimensionalityReduction
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import CountVectorizer
from bertopic.vectorizers import ClassTfidfTransformer
from presidio_analyzer.nlp_engine import SpacyNlpEngine
from PySide6.QtWidgets import QApplication
import nltk
from argumentGenerator import configure_representation_model


def log(ui, mensaje):
    ui.plainTextEditValidacionEntrenamiento.appendPlainText(mensaje)
    QApplication.processEvents()


def train_model(dataset, ui):

    ui.plainTextEditValidacionEntrenamiento.clear()
    QApplication.processEvents()
    log(ui, "Iniciando entrenamiento del modelo...")

    df_titulares = pd.read_csv(f"datasets/{dataset}/titulares.csv", sep=",")
    listaTitulares = df_titulares["nombreTitular"].tolist()
    general_cfg = load_json("bertopic_config.json")

    if (general_cfg == None):
        return False, None

    selection_cfg = general_cfg["selection"]
    if (selection_cfg["anonymize_headlines"]):
        log(ui, "Procesando anonimización...")
        nlp_engine = SpacyNlpEngine(
            models=[
                {
                    "lang_code": "en",
                    "model_name": "en_core_web_trf"
                }
            ]
        )
        listaTitulares = anonymize(listaTitulares, nlp_engine)
        log(ui, "¡Anonimización completada!")
        if (selection_cfg["remove_anonymized_tags"]):
            log(ui, "Eliminando etiquetas anonimizadas...")
            listaTitulares = [remove_anonymized_tags(
                l) for l in listaTitulares]
        log(ui, "¡Etiquetas eliminadas!")

    emb_cfg = general_cfg["embedding_model"]
    embedding_model = SentenceTransformer(selection_cfg["model_name"])
    log(ui, "Generando embeddings para el cálculo...")
    embeddings = embedding_model.encode(
        listaTitulares, show_progress_bar=True, normalize_embeddings=emb_cfg["normalize_embeddings"])
    log(ui, "¡Embeddings generados!")

    log(ui, "Ajustando algoritmos y LLMs...")
    umap_cfg = general_cfg["umap"]
    pca_cfg = general_cfg["pca"]
    match selection_cfg["dimensionality_reduction"]:
        case "umap":
            dr_algorithm = UMAP(n_neighbors=umap_cfg["n_neighbors"], n_components=umap_cfg["n_components"], min_dist=umap_cfg["min_dist"], metric=umap_cfg["metric"],
                                random_state=umap_cfg["random_state"], low_memory=umap_cfg["low_memory"])
        case "pca":
            dr_algorithm = PCA(
                n_components=pca_cfg["n_components"], random_state=pca_cfg["random_state"])
        case "none":
            dr_algorithm = BaseDimensionalityReduction()
        case _:
            print("Algoritmo de reducción no válido.")
            return False, None

    match selection_cfg["clustering"]:
        case "hdbscan":
            hdbscan_cfg = general_cfg["hdbscan"]
            cls_algorithm = HDBSCAN(min_cluster_size=hdbscan_cfg["min_cluster_size"], min_samples=hdbscan_cfg["min_samples"],
                                    metric=hdbscan_cfg["metric"], cluster_selection_method=hdbscan_cfg["cluster_selection_method"], prediction_data=True)
        case "kmeans":
            kmeans_cfg = general_cfg["kmeans"]
            cls_algorithm = KMeans(
                n_clusters=kmeans_cfg["n_clusters"], init=kmeans_cfg["init"], random_state=kmeans_cfg["random_state"])
        case _:
            print("Algoritmo de clustering no válido.")
            return False, None

    vec_cfg = general_cfg["vectorizer"]

    nltk.download('stopwords')

    stop_eng = stopwords.words('english')
    stop_total = stop_eng + \
        vec_cfg["custom_stopwords"]
    vectorizer_model = CountVectorizer(
        stop_words=stop_total, ngram_range=tuple(vec_cfg["ngram_range"]), lowercase=vec_cfg["lowercase"])

    ctfidf_model = ClassTfidfTransformer(reduce_frequent_words=True)
    representation_model = configure_representation_model(dataset=dataset,
                                                          model_name=selection_cfg["llm_model_name"])
    log(ui, "¡Ajuste completado!")

    topic_model = BERTopic(
        embedding_model=embedding_model,
        umap_model=dr_algorithm,
        hdbscan_model=cls_algorithm,
        vectorizer_model=vectorizer_model,
        ctfidf_model=ctfidf_model,
        representation_model=representation_model,
        calculate_probabilities=True,
        verbose=True,
        language='english'
    )

    log(ui, "Entrenando modelo...")
    topics, probs = topic_model.fit_transform(
        listaTitulares, embeddings)
    log(ui, "¡Modelo entrenado!")
    log(ui, "Generando embeddings de visulaización...")
    if (umap_cfg["n_components"] > 2):
        visualization_embeddings = reduced_visualization_embeddings(embeddings)
    else:
        visualization_embeddings = embeddings
    log(ui, "¡Embeddings generados!")

    log(ui, "Generando gráficos...")

    final_df = topic_model.get_topic_info()
    final_df["Name"] = final_df["Name"].str.split("_", n=1).str[1]
    final_df.to_csv(f"datasets/{dataset}/topics.csv", sep=",", index=False)

    try:
        fig = topic_model.visualize_hierarchy()
        fig.write_html(f"datasets/{dataset}/mapa_jerarquico.html")
    except Exception as e:
        log(ui,
            f"No se puedo generar el gráfico de jerarquicos interactivo por la excepción {e}")

    try:
        fig = topic_model.visualize_documents(
            listaTitulares.copy(),
            hide_annotations=True,
            custom_labels=True,
            reduced_embeddings=visualization_embeddings
        )
        fig.write_html(f"datasets/{dataset}/mapa_documentos.html")
    except Exception as e:
        log(ui,
            f"No se puedo generar el mapa de doocumentos interactivo por la excepción {e}")

    try:
        fig = topic_model.visualize_heatmap()
        fig.write_html(f"datasets/{dataset}/mapa_calor.html")
    except Exception as e:
        log(ui,
            f"No se puedo generar el mapa de calor interactivo por la excepción {e}")

    try:
        fig = topic_model.visualize_document_datamap(
            listaTitulares,
            reduced_embeddings=visualization_embeddings,
            interactive=False
        )
        fig.savefig(
            f"datasets/{dataset}/datamap.png",
            bbox_inches="tight"
        )
    except Exception as e:
        log(ui,
            f"No se puedo generar el mapa de documentos estático por la excepción {e}")

    log(ui, "¡Generación de gráficos completada!")

    return True, topic_model
