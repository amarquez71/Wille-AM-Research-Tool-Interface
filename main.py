from PySide6.QtWidgets import QFileDialog
from pathlib import Path
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog
from PySide6.QtGui import QIcon
import sys
import pandas as pd
import time
from utils import load_json
from PySide6.QtWidgets import QApplication, QMainWindow
import rssWebscraper
from MainFront import Ui_VentanaPrincipal
import os
import json
import mediaBiasJSONprocessing
import warning_config
import customizableBertopic
import sentimentAnalyzerTuner

DELTAS = ["days", "weeks", "months", "years"]


# Carpeta datasets/ al mismo nivel que main.py
DIR_DATASETS = Path(__file__).resolve().parent / "datasets"


def validar_busqueda(ui):
    """Devuelve True si el formulario es válido. Si no, escribe los errores en Validación."""
    errores = []

    if not ui.lineEditTema.text().strip():
        errores.append("Falta el tema principal.")

    if not (ui.groupBoxTemporal.isChecked() or ui.groupBoxSubtemas.isChecked()):
        errores.append(
            "Activa al menos una búsqueda (temporal o por subtemas).")

    if not ui.lineEditIdOffset.text().strip().isdecimal():
        errores.append("El ID offset debe ser un número entero.")

    if ui.comboBoxModoDocumento.currentIndex() == 0:
        # Nuevo dataset: nombre válido y que no exista ya esa carpeta
        nombre = ui.lineEditNombreDocumento.text().strip()
        if len(nombre) == 0:
            errores.append("Falta el nombre del nuevo documento.")
        elif any(c in nombre for c in '/\\:*?"<>|') or nombre in (".", ".."):
            errores.append("El nombre contiene caracteres no válidos.")
        elif (DIR_DATASETS / nombre).exists():
            errores.append(f"Ya existe un dataset llamado '{nombre}'.")
    else:
        # Añadir a dataset existente: la carpeta tiene que existir
        ruta = ui.labelRutaCsv.text()
        if not os.path.isdir(ruta):
            errores.append(
                "El dataset seleccionado no existe o no se ha elegido ninguno.")

    for error in errores:
        ui.plainTextEditValidacion.appendPlainText(f"✘ {error}")

    return not errores


def seleccionar_txt(ventana, ui):
    ruta, _ = QFileDialog.getOpenFileName(
        ventana, "Seleccionar TXT", "", "Archivos de texto (*.txt)"
    )
    if not ruta:  # el usuario canceló el diálogo
        return

    try:
        with open(ruta, encoding="utf-8-sig") as f:
            contenido = f.read()
    except (OSError, UnicodeDecodeError) as e:
        ui.plainTextEditEstado.appendPlainText(
            f"✘ No se pudo leer el archivo: {e}")
        return

    ui.labelRutaTxt.setText(ruta)
    ui.plainTextEditListaTemas.setPlainText(contenido)


def seleccionar_dataset_enCreador(ventana, ui):
    ruta = QFileDialog.getExistingDirectory(
        ventana, "Seleccionar dataset", str(DIR_DATASETS)
    )
    if not ruta:  # el usuario canceló el diálogo
        return

    carpeta = Path(ruta).resolve()
    if DIR_DATASETS not in carpeta.parents:
        ui.plainTextEditEstado.appendPlainText(
            "✘ Elige una carpeta dentro de datasets/."
        )
        return

    ui.labelRutaCsv.setText(str(carpeta))


def efectuar_busqueda(ui):
    ui.plainTextEditValidacion.clear()
    if not validar_busqueda(ui):
        return
    ui.plainTextEditValidacion.appendPlainText(
        "✔ Validación correcta. Efectuando búsqueda...")

    ui.pushButtonBuscar.setEnabled(False)
    QApplication.processEvents()
    try:
        sobrescribir_json(ui)
        rssWebscraper.scraper(ui)
    finally:
        ui.pushButtonBuscar.setEnabled(True)


def sobrescribir_json(ui):

    config = load_json("scraper_config.json")

    config["id_offset"] = int(ui.lineEditIdOffset.text().strip())
    config["main_topic"] = ui.lineEditTema.text().strip()
    config["append"] = ui.comboBoxModoDocumento.currentIndex() == 1
    if (config["append"]):
        config["current_dataset"] = Path(ui.labelRutaCsv.text()).name
    else:
        config["current_dataset"] = ui.lineEditNombreDocumento.text().strip()

    config["temporal_search"]["active"] = ui.groupBoxTemporal.isChecked()
    config["temporal_search"]["start_date"] = ui.dateEditFechaInicial.date(
    ).toString("yyyy-MM-dd")
    config["temporal_search"]["iterations"] = ui.spinBoxIteraciones.value()
    config["temporal_search"]["delta"] = DELTAS[ui.comboBoxIncremento.currentIndex()]

    config["theme_based_search"]["active"] = ui.groupBoxSubtemas.isChecked()
    config["theme_based_search"]["subtopics"] = [
        t.strip()
        for t in ui.plainTextEditListaTemas.toPlainText().splitlines()
        if t.strip()
    ]

    with open("config/scraper_config.json", "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4, ensure_ascii=False)


def seleccionar_dataset_enAnalizadorMedios(ventana, ui):
    ruta = QFileDialog.getExistingDirectory(
        ventana, "Seleccionar dataset a analizar", str(DIR_DATASETS)
    )
    if not ruta:  # el usuario canceló el diálogo
        return

    ui.plainTextEditValidacionMedios.clear()

    carpeta = Path(ruta).resolve()
    if DIR_DATASETS not in carpeta.parents:
        ui.plainTextEditValidacionMedios.appendPlainText(
            "✘ Elige una carpeta dentro de datasets/."
        )
        return

    ui.labelRutaDatasetMedios.setText(str(carpeta))


def validar_analisis_medios(ui):
    """Devuelve True si hay un dataset válido con su medios-urls.csv. Si no, escribe los errores en Validación."""
    errores = []
    carpeta = Path(ui.labelRutaDatasetMedios.text())

    if not carpeta.is_dir() or DIR_DATASETS not in carpeta.resolve().parents:
        errores.append("Selecciona un dataset existente dentro de datasets/.")
    elif not (carpeta / "medios-urls.csv").is_file():
        errores.append(
            f"No existe {"medios-urls.csv"} dentro del dataset '{carpeta.name}'.")

    for error in errores:
        ui.plainTextEditValidacionMedios.appendPlainText(f"✘ {error}")

    return not errores


def mostrar_inclinaciones_medios(ui, tuplas_temas, tuplas_politica):
    def formatear(tuplas):
        return "\n".join(f"{valor}: {n}" for valor, n in tuplas)

    ui.plainTextEditInclinacionTemasMedios.setPlainText(
        formatear(tuplas_temas))
    ui.plainTextEditInclinacionPoliticaMedios.setPlainText(
        formatear(tuplas_politica))


def analizar_medios(ui):
    ui.plainTextEditValidacionMedios.clear()
    if not validar_analisis_medios(ui):
        return
    ui.plainTextEditValidacionMedios.appendPlainText("✔ Validación correcta.")
    QApplication.processEvents()

    nombre_dataset = Path(ui.labelRutaDatasetMedios.text()).name

    ui.pushButtonAnalizarMedios.setEnabled(False)
    QApplication.processEvents()
    try:
        total, coincidencias, nulos, incT, incP = mediaBiasJSONprocessing.processSearch(
            nombre_dataset)
        ui.labelRegistrosTotalesMedios.setText(str(total))
        ui.labelCoincidenciasMedios.setText(str(coincidencias))
        ui.labelNulosMedios.setText(str(nulos))
        mostrar_inclinaciones_medios(ui, incT, incP)
    finally:
        ui.pushButtonAnalizarMedios.setEnabled(True)
        habilitar_operaciones_medios(ui, True)


def habilitar_operaciones_medios(ui, habilitado):
    ui.pushButtonEliminarNulosMedios.setEnabled(habilitado)
    ui.pushButtonPrimeraCoincidenciaMedios.setEnabled(habilitado)
    ui.pushButtonUltimaCoincidenciaMedios.setEnabled(habilitado)


def cargar_info_mbfc(ui):
    """Lee infoMBFC_medios.csv del dataset seleccionado.
    Devuelve (df, ruta), o (None, None) si falla (el error va al panel de Validación)."""
    ui.plainTextEditValidacionMedios.clear()
    ruta = Path(ui.labelRutaDatasetMedios.text()) / "infoMBFC_medios.csv"

    if not ruta.is_file():
        ui.plainTextEditValidacionMedios.appendPlainText(
            f"✘ No existe {"infoMBFC_medios.csv"} dentro del dataset '{ruta.parent.name}'.")
        return None, None

    try:
        # dtype=str: se reescribe tal cual, sin convertir IDs a decimales (12 -> 12.0)
        df = pd.read_csv(ruta, dtype=str)
    except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError, OSError) as e:
        ui.plainTextEditValidacionMedios.appendPlainText(
            f"✘ No se pudo leer {"infoMBFC_medios.csv"}: {e}")
        return None, None

    return df, ruta


def faltan_columnas(ui, df, columnas):
    """Escribe en Validación las columnas que faltan. Devuelve True si falta alguna."""
    faltan = [c for c in columnas if c not in df.columns]
    if faltan:
        ui.plainTextEditValidacionMedios.appendPlainText(
            f"✘ {"infoMBFC_medios.csv"} no tiene la(s) columna(s): {', '.join(faltan)}.")
    return bool(faltan)


COLUMNAS_ESTADISTICAS = ["coincidencia",
                         "inclinacionTemas", "inclinacionPolitica"]


def mostrar_estadisticas_medios(ui, df):
    ui.labelRegistrosTotalesMedios.setText(str(len(df)))
    ui.labelCoincidenciasMedios.setText(
        str(int(df["coincidencia"].notna().sum())))
    ui.labelNulosMedios.setText(str(int(df["coincidencia"].isna().sum())))

    def formatear(serie):
        return "\n".join(f"{valor}: {n}" for valor, n in serie.value_counts().items())

    ui.plainTextEditInclinacionTemasMedios.setPlainText(
        formatear(df["inclinacionTemas"]))
    ui.plainTextEditInclinacionPoliticaMedios.setPlainText(
        formatear(df["inclinacionPolitica"]))


def eliminar_nulos_medios(ui):
    df, ruta = cargar_info_mbfc(ui)
    if df is None or faltan_columnas(ui, df, COLUMNAS_ESTADISTICAS):
        return
    df = df.dropna()
    df.to_csv(ruta, index=False, encoding="utf-8")
    mostrar_estadisticas_medios(ui, df)


def reducir_coincidencias_medios(ui, keep):
    """keep: 'first' o 'last'."""
    df, ruta = cargar_info_mbfc(ui)
    if df is None or faltan_columnas(ui, df, ["IDmedio"] + COLUMNAS_ESTADISTICAS):
        return
    df = df.drop_duplicates(subset="IDmedio", keep=keep)
    df.to_csv(ruta, index=False, encoding="utf-8")
    mostrar_estadisticas_medios(ui, df)


def sobrescribir_json_bertopic(ui):

    config = load_json("bertopic_config.json")

    # ==========================================================
    # SELECCIÓN DE MODELOS Y ALGORITMOS
    # ==========================================================

    selection = config.setdefault("selection", {})

    selection["anonymize_headlines"] = (
        ui.checkBoxAnonimizarTitulares.isChecked()
    )

    selection["remove_anonymized_tags"] = (
        ui.checkBoxEliminarEtiquetasAnonimizadas.isChecked()
    )

    selection["llm_model_name"] = (
        ui.lineEditModeloLLM.text().strip()
    )

    selection["model_name"] = (
        ui.comboBoxModeloEmbeddings.currentText().strip()
    )

    # Reducción dimensional
    reduccion = ui.comboBoxReduccion.currentText().strip().lower()

    equivalencias_reduccion = {
        "umap": "umap",
        "pca": "pca",
        "ninguna": "none"
    }

    selection["dimensionality_reduction"] = (
        equivalencias_reduccion.get(reduccion, "umap")
    )

    # Algoritmo de clustering
    clustering = ui.comboBoxClustering.currentText().strip().lower()

    selection["clustering"] = clustering

    # ==========================================================
    # CONFIGURACIÓN DE EMBEDDINGS
    # ==========================================================

    embedding = config.setdefault("embedding_model", {})

    embedding["normalize_embeddings"] = (
        ui.checkBoxNormalizarEmbeddings.isChecked()
    )

    # ==========================================================
    # CONFIGURACIÓN UMAP
    # ==========================================================

    umap = config.setdefault("umap", {})

    umap["n_neighbors"] = ui.spinBoxUMAPNeighbors.value()
    umap["n_components"] = ui.spinBoxUMAPComponents.value()
    umap["min_dist"] = ui.doubleSpinBoxUMAPMinDist.value()
    umap["metric"] = ui.comboBoxUMAPMetric.currentText().strip()
    umap["random_state"] = ui.spinBoxUMAPRandomState.value()
    umap["low_memory"] = ui.checkBoxUMAPLowMemory.isChecked()

    # ==========================================================
    # CONFIGURACIÓN PCA
    # ==========================================================

    pca = config.setdefault("pca", {})

    pca["n_components"] = ui.spinBoxPCAComponents.value()
    pca["random_state"] = ui.spinBoxPCARandomState.value()

    # ==========================================================
    # CONFIGURACIÓN HDBSCAN
    # ==========================================================

    hdbscan = config.setdefault("hdbscan", {})

    hdbscan["min_cluster_size"] = ui.spinBoxHDBMinCluster.value()
    hdbscan["min_samples"] = ui.spinBoxHDBMinSamples.value()
    hdbscan["metric"] = ui.comboBoxHDBMetric.currentText().strip()
    hdbscan["cluster_selection_method"] = (
        ui.comboBoxHDBSelection.currentText().strip()
    )

    # ==========================================================
    # CONFIGURACIÓN KMEANS
    # ==========================================================

    kmeans = config.setdefault("kmeans", {})

    kmeans["n_clusters"] = ui.spinBoxKMeansClusters.value()
    kmeans["init"] = ui.comboBoxKMeansInit.currentText().strip()
    kmeans["random_state"] = ui.spinBoxKMeansRandom.value()

    # ==========================================================
    # CONFIGURACIÓN DEL VECTORIZADOR
    # ==========================================================

    vectorizer = config.setdefault("vectorizer", {})

    vectorizer["custom_stopwords"] = [
        palabra.strip()
        for palabra in ui.plainTextEditStopwords.toPlainText().splitlines()
        if palabra.strip()
    ]

    vectorizer["ngram_range"] = [
        ui.spinBoxNgramMin.value(),
        ui.spinBoxNgramMax.value()
    ]

    vectorizer["lowercase"] = ui.checkBoxLowercase.isChecked()

    # ==========================================================
    # GUARDAR CONFIGURACIÓN
    # ==========================================================

    with open("config/bertopic_config.json", "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4, ensure_ascii=False)


def seleccionar_dataset_enBertopic(ventana, ui):
    ruta = QFileDialog.getExistingDirectory(
        ventana, "Seleccionar dataset a analizar", str(DIR_DATASETS)
    )
    if not ruta:  # el usuario canceló el diálogo
        return

    ui.plainTextEditValidacionEntrenamiento.clear()

    carpeta = Path(ruta).resolve()
    if DIR_DATASETS not in carpeta.parents:
        ui.plainTextEditValidacionEntrenamiento.appendPlainText(
            "✘ Elige una carpeta dentro de datasets/."
        )
        return

    ui.labelRutaDataset.setText(str(carpeta))


def validar_entrenamiento(ui):
    """Devuelve True si hay un dataset válido con su titulares.csv. Si no, escribe los errores en Validación."""
    errores = []
    carpeta = Path(ui.labelRutaDataset.text())

    if not carpeta.is_dir() or DIR_DATASETS not in carpeta.resolve().parents:
        errores.append("Selecciona un dataset existente dentro de datasets/.")
    elif not (carpeta / "titulares.csv").is_file():
        errores.append(
            f"No existe {"titulares.csv"} dentro del dataset '{carpeta.name}'.")

    for error in errores:
        ui.plainTextEditValidacionEntrenamiento.appendPlainText(f"✘ {error}")

    return not errores


def efectuar_entrenamiento(ui):
    ui.plainTextEditValidacionEntrenamiento.clear()
    if not validar_entrenamiento(ui):
        return
    ui.plainTextEditValidacionEntrenamiento.appendPlainText(
        "✔ Validación correcta.")
    QApplication.processEvents()

    nombre_dataset = Path(ui.labelRutaDataset.text()).name

    ui.pushButtonEntrenarModelo.setEnabled(False)
    QApplication.processEvents()
    try:
        sobrescribir_json_bertopic(ui)
        customizableBertopic.train_model(nombre_dataset, ui)
    finally:
        ui.pushButtonEntrenarModelo.setEnabled(True)

# ==========================================================
# EVALUADOR DE TITULARES
# ==========================================================


def seleccionar_dataset_enEvaluador(ventana, ui):
    ruta = QFileDialog.getExistingDirectory(
        ventana, "Seleccionar dataset a evaluar", str(DIR_DATASETS)
    )
    if not ruta:  # el usuario canceló el diálogo
        return

    ui.plainTextEditValidacionEvaluador.clear()

    carpeta = Path(ruta).resolve()
    if DIR_DATASETS not in carpeta.parents:
        ui.plainTextEditValidacionEvaluador.appendPlainText(
            "✘ Elige una carpeta dentro de datasets/."
        )
        return

    ui.labelRutaDatasetEvaluador.setText(str(carpeta))

    # Nuevo dataset: se pierde la evaluación anterior y ambos botones se bloquean
    # hasta comprobar que el dataset se ha cargado correctamente.
    ui.dataset_evaluado = None
    reiniciar_estadisticas_evaluador(ui)
    establecer_botones_evaluador(ui, evaluacion=False, mejora=False)

    if validar_evaluacion(ui):
        ui.plainTextEditValidacionEvaluador.appendPlainText(
            "✔ Dataset cargado correctamente.")
        establecer_botones_evaluador(ui, evaluacion=True, mejora=False)


def reiniciar_estadisticas_evaluador(ui):
    """Vuelve a poner '–' en todos los campos de ambos apartados de estadísticas."""
    for etiquetas in (
        (ui.labelNumTitularesIni, ui.labelNegativosIni, ui.labelPositivosIni,
         ui.labelNeutrosIni, ui.labelMediaIni, ui.labelCumplenMinimoIni),
        (ui.labelNumTitularesPost, ui.labelNegativosPost, ui.labelPositivosPost,
         ui.labelNeutrosPost, ui.labelMediaPost, ui.labelCumplenMinimoPost),
    ):
        for etiqueta in etiquetas:
            etiqueta.setText("–")


def mostrar_estadisticas_evaluador(ui, stats, post):
    """stats: (total, negativos, positivos, neutros, media, cumplen_minimo).
    post=False -> Evaluación inicial; post=True -> Evaluación post-mejora."""
    total, negativos, positivos, neutros, media, cumplen = stats
    if post:
        etiquetas = (ui.labelNumTitularesPost, ui.labelNegativosPost, ui.labelPositivosPost,
                     ui.labelNeutrosPost, ui.labelMediaPost, ui.labelCumplenMinimoPost)
    else:
        etiquetas = (ui.labelNumTitularesIni, ui.labelNegativosIni, ui.labelPositivosIni,
                     ui.labelNeutrosIni, ui.labelMediaIni, ui.labelCumplenMinimoIni)

    valores = (str(total), str(negativos), str(positivos),
               str(neutros), f"{media:.3f}", str(cumplen))
    for etiqueta, valor in zip(etiquetas, valores):
        etiqueta.setText(valor)


def validar_evaluacion(ui):
    """Devuelve True si hay un dataset válido con su titulares.csv. Si no, escribe los errores en Validación."""
    errores = []
    carpeta = Path(ui.labelRutaDatasetEvaluador.text())

    if not carpeta.is_dir() or DIR_DATASETS not in carpeta.resolve().parents:
        errores.append("Selecciona un dataset existente dentro de datasets/.")
    elif not (carpeta / "titulares.csv").is_file():
        errores.append(
            f"No existe titulares.csv dentro del dataset '{carpeta.name}'.")

    for error in errores:
        ui.plainTextEditValidacionEvaluador.appendPlainText(f"✘ {error}")

    return not errores


def validar_mejora(ui):
    """Devuelve True si hay dataset válido y ya se ha evaluado ESE dataset."""
    if not validar_evaluacion(ui):
        return False

    errores = []
    if ui.dataset_evaluado != ui.labelRutaDatasetEvaluador.text():
        errores.append(
            "Debes efectuar la evaluación de este dataset antes de efectuar la mejora.")

    for error in errores:
        ui.plainTextEditValidacionEvaluador.appendPlainText(f"✘ {error}")

    return not errores


def efectuar_evaluacion(ui):
    ui.plainTextEditValidacionEvaluador.clear()
    if not validar_evaluacion(ui):
        return
    ui.plainTextEditValidacionEvaluador.appendPlainText(
        "✔ Validación correcta. Efectuando evaluación...")
    QApplication.processEvents()

    nombre_dataset = Path(ui.labelRutaDatasetEvaluador.text()).name
    minimo = ui.doubleSpinBoxSentimientoMinimo.value()

    establecer_botones_evaluador(ui, evaluacion=False, mejora=False)
    QApplication.processEvents()
    evaluado = False
    try:
        ui.dataset_evaluado = None
        stats = sentimentAnalyzerTuner.evaluarTemas(nombre_dataset, minimo)
        mostrar_estadisticas_evaluador(ui, stats, post=False)
        ui.dataset_evaluado = ui.labelRutaDatasetEvaluador.text()
        evaluado = True
        ui.plainTextEditValidacionEvaluador.appendPlainText(
            "✔ Evaluación completada.")
    except Exception as e:
        ui.plainTextEditValidacionEvaluador.appendPlainText(
            f"✘ Error durante la evaluación: {e}")
    finally:
        # Éxito: evaluación deshabilitada y mejora habilitada.
        # Fallo: se puede reintentar la evaluación, pero no mejorar.
        establecer_botones_evaluador(
            ui, evaluacion=not evaluado, mejora=evaluado)


def efectuar_mejora(ui):
    ui.plainTextEditValidacionEvaluador.clear()
    if not validar_mejora(ui):
        return
    ui.plainTextEditValidacionEvaluador.appendPlainText(
        "✔ Validación correcta. Efectuando mejora...")
    QApplication.processEvents()

    nombre_dataset = Path(ui.labelRutaDatasetEvaluador.text()).name
    minimo = ui.doubleSpinBoxSentimientoMinimo.value()
    eliminar = ui.checkBoxEliminarNoCumplen.isChecked()

    establecer_botones_evaluador(ui, evaluacion=False, mejora=False)
    QApplication.processEvents()
    try:
        stats = sentimentAnalyzerTuner.mejorarTemas(
            nombre_dataset, minimo, eliminar)
        mostrar_estadisticas_evaluador(ui, stats, post=True)
        ui.plainTextEditValidacionEvaluador.appendPlainText(
            "✔ Mejora completada.")
    except Exception as e:
        ui.plainTextEditValidacionEvaluador.appendPlainText(
            f"✘ Error durante la mejora: {e}")
    finally:
        # La evaluación sigue deshabilitada; solo se vuelve a habilitar
        # al cargar otro dataset.
        establecer_botones_evaluador(ui, evaluacion=False, mejora=True)


def establecer_botones_evaluador(ui, evaluacion, mejora):
    """Habilita o deshabilita los botones Efectuar evaluación / Efectuar mejora."""
    ui.pushButtonEfectuarEvaluacion.setEnabled(evaluacion)
    ui.pushButtonEfectuarMejora.setEnabled(mejora)


def main():

    app = QApplication(sys.argv)

    ventana = QMainWindow()
    ui = Ui_VentanaPrincipal()
    ui.setupUi(ventana)
    ui.dataset_evaluado = None
    establecer_botones_evaluador(ui, evaluacion=False, mejora=False)
    habilitar_operaciones_medios(ui, False)
    ui.pushButtonBuscar.clicked.connect(lambda: efectuar_busqueda(ui))
    ui.pushButtonSeleccionarTxt.clicked.connect(
        lambda: seleccionar_txt(ventana, ui))
    ui.pushButtonSeleccionarCsv.clicked.connect(  # Este es el seleccionar dataset del creador de datasets
        lambda: seleccionar_dataset_enCreador(ventana, ui))
    ui.pushButtonSeleccionarDatasetMedios.clicked.connect(lambda:
                                                          seleccionar_dataset_enAnalizadorMedios(ventana, ui))
    ui.pushButtonAnalizarMedios.clicked.connect(lambda: analizar_medios(ui))
    ui.pushButtonEliminarNulosMedios.clicked.connect(
        lambda: eliminar_nulos_medios(ui))
    ui.pushButtonPrimeraCoincidenciaMedios.clicked.connect(
        lambda: reducir_coincidencias_medios(ui, "first"))
    ui.pushButtonUltimaCoincidenciaMedios.clicked.connect(
        lambda: reducir_coincidencias_medios(ui, "last"))
    ui.pushButtonSeleccionarDataset.clicked.connect(
        # dataset bertopic
        lambda: seleccionar_dataset_enBertopic(ventana, ui))
    ui.pushButtonEntrenarModelo.clicked.connect(
        lambda: efectuar_entrenamiento(ui))
    ui.pushButtonSeleccionarDatasetEvaluador.clicked.connect(
        lambda: seleccionar_dataset_enEvaluador(ventana, ui))
    ui.pushButtonEfectuarEvaluacion.clicked.connect(
        lambda: efectuar_evaluacion(ui))
    ui.pushButtonEfectuarMejora.clicked.connect(
        lambda: efectuar_mejora(ui))
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
