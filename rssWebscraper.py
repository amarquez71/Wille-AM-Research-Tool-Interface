
from contextlib import redirect_stdout
from utils import UnionFind, load_json
import time
from dateutil.relativedelta import relativedelta
from pathlib import Path
from datetime import date, datetime
import feedparser
import pandas as pd
from urllib.parse import quote_plus
from PySide6.QtWidgets import QApplication


def log(ui, mensaje):
    ui.plainTextEditEstado.appendPlainText(mensaje)
    QApplication.processEvents()


def diagnostico_dataframe(df, dataset):

    with open(f"datasets/{dataset}/report_titulares.txt", "w", encoding="utf-8") as file:
        with redirect_stdout(file):

            print("\n========== DIAGNÓSTICO DEL DATASET ==========\n")

            print(f"Registros: {df.shape[0]}")
            print(f"Columnas: {df.shape[1]}")

            print("\n--- VALORES NULOS ---")
            print(df.isnull().sum())

            print("\n--- DUPLICADOS ---")
            print(
                f"Titulares duplicados: {df.duplicated(subset=['nombreTitular']).sum()}")
            if "IDtitular" in df.columns:
                print(f"IDs duplicados: {df['IDtitular'].duplicated().sum()}")

            print("\n--- DISTRIBUCIÓN POR KEYWORD ---")
            if "keyWord" in df.columns:
                conteo = df["keyWord"].value_counts(dropna=False)
                porcentaje = df["keyWord"].value_counts(
                    normalize=True, dropna=False) * 100
                for clase, n in conteo.items():
                    print(f"{clase}: {n} filas ({porcentaje[clase]:.2f}%)")
                print(
                    f"Total de clases: {df['keyWord'].nunique(dropna=False)}")
            else:
                print("La columna 'keyWord' no existe en el DataFrame.")

            print("\n--- MEDIOS SIN ELIMINAR DUPLICADOS ---")
            if "nombreMedio" in df.columns and "urlMedio" in df.columns:
                print(f"URLs únicas: {df['urlMedio'].nunique()}")
                print(f"Medios únicos: {df['nombreMedio'].nunique()}")
                print(
                    f"Pares URL-Medio únicos: {len(df[['urlMedio', 'nombreMedio']].drop_duplicates())}")
                print("Si el número de URLs unicas y el número de medios únicos no coinciden, significa que hay URLs que pueden referirse a varios nombres de medios o viceversa")

            print("Eliminando duplicados...")
            df = df.drop_duplicates(
                subset=["nombreTitular"], keep="last").reset_index(drop=True)

            print("\n--- MEDIOS TRAS ELIMINAR DUPLICADOS ---")
            if "nombreMedio" in df.columns and "urlMedio" in df.columns:
                print(f"URLs únicas: {df['urlMedio'].nunique()}")
                print(f"Medios únicos: {df['nombreMedio'].nunique()}")
                print(
                    f"Pares URL-Medio únicos: {len(df[['urlMedio', 'nombreMedio']].drop_duplicates())}")
                print("Si el número de URLs unicas y el número de medios únicos no coinciden, significa que hay URLs que pueden referirse a varios nombres de medios o viceversa")

            print("\n=============================================\n")

    return df


def process_time_iteration(origin_date, delta):
    new_date = None
    match delta:
        case "days":
            new_date = origin_date - relativedelta(days=1)
        case "weeks":
            new_date = origin_date - relativedelta(weeks=1)
        case "months":
            new_date = origin_date - relativedelta(months=1)
        case "years":
            new_date = origin_date - relativedelta(years=1)
    return new_date


def form_query(busquedaTemporal, busquedaTematica, topicoPrincipal, new_date, origin_date, subtopic=""):
    if (busquedaTematica and not busquedaTemporal):
        return f'intitle:"{topicoPrincipal}" ("{subtopic}")'
    elif (busquedaTemporal and not busquedaTematica):
        return f'intitle:"{topicoPrincipal}" after:{new_date} before:{origin_date}'
    else:
        return f'intitle:"{topicoPrincipal}" ("{subtopic}") after:{new_date} before:{origin_date}'


def scraper(ui):

    ui.plainTextEditEstado.clear()
    QApplication.processEvents()

    log(ui, "Cargando ajustes generales...")

    general_cfg = load_json("scraper_config.json")

    current_dataset = general_cfg["current_dataset"]
    topicoPrincipal = general_cfg["main_topic"]
    append = general_cfg["append"]
    idOffset = general_cfg["id_offset"]
    nIteraciones = general_cfg["temporal_search"]["iterations"]
    busquedaTemporal = general_cfg["temporal_search"]["active"]
    busquedaTematica = general_cfg["theme_based_search"]["active"]

    origin_date = datetime.strptime(
        general_cfg["temporal_search"]["start_date"], "%Y-%m-%d").date()
    new_date = process_time_iteration(
        origin_date, general_cfg["temporal_search"]["delta"])

    dataTitulares = {
        "IDtitular": [],
        "temaBusqueda": [],
        "nombreTitular": [],
        "nombreMedio": [],
        "urlMedio": [],
        "enlace": [],
        "fechaPublicacion": [],
        "keyWord": []
    }

    idTitular = idOffset

    if (busquedaTemporal and not busquedaTematica):
        log(ui, "Comenzando búsqueda temporal.")
        for i in range(0, nIteraciones):

            query = f'intitle:"{topicoPrincipal}" after:{new_date} before:{origin_date}'
            url = f"https://news.google.com/rss/search?q={quote_plus(query)}&hl=en-US&gl=US&ceid=US%3Aen"
            feed = feedparser.parse(url)

            while (feed.get("status") != 200 or feed.bozo):
                time.sleep(5)
                feed = feedparser.parse(url)

            for entry in feed.entries:
                dataTitulares["IDtitular"].append(idTitular)
                dataTitulares["temaBusqueda"].append(topicoPrincipal)
                idTitular = idTitular + 1
                dataTitulares["nombreTitular"].append(entry.title)
                infoMedio = entry.source
                dataTitulares["nombreMedio"].append(infoMedio["title"])
                dataTitulares["urlMedio"].append(infoMedio["href"])
                dataTitulares["enlace"].append(entry.link)
                dataTitulares["fechaPublicacion"].append(entry.published)
                dataTitulares["keyWord"].append("General")

            origin_date = process_time_iteration(
                origin_date, general_cfg["temporal_search"]["delta"])
            new_date = process_time_iteration(
                new_date, general_cfg["temporal_search"]["delta"])

            time.sleep(2)
        log(ui, "¡Búsqueda completada!")

    if (busquedaTematica and not busquedaTemporal):
        log(ui, "Comenzando búsqueda temática.")
        subtopics = general_cfg["theme_based_search"]["subtopics"]
        t = 0
        for topic in subtopics:
            query = f'intitle:"{topicoPrincipal}" ("{topic}")'
            url = f"https://news.google.com/rss/search?q={quote_plus(query)}&hl=en-US&gl=US&ceid=US%3Aen"
            feed = feedparser.parse(url)

            while (feed.get("status") != 200 or feed.bozo):
                time.sleep(5)
                feed = feedparser.parse(url)

            for entry in feed.entries:
                dataTitulares["IDtitular"].append(idTitular)
                dataTitulares["temaBusqueda"].append(topicoPrincipal)
                idTitular = idTitular + 1
                dataTitulares["nombreTitular"].append(entry.title)
                infoMedio = entry.source
                dataTitulares["nombreMedio"].append(infoMedio["title"])
                dataTitulares["urlMedio"].append(infoMedio["href"])
                dataTitulares["enlace"].append(entry.link)
                dataTitulares["fechaPublicacion"].append(entry.published)
                dataTitulares["keyWord"].append(topic)

            time.sleep(2)
            t = t + 1
        log(ui, "¡Búsqueda completada!")

    if (busquedaTemporal and busquedaTematica):
        log(ui, "Comenzando búsqueda mixta.")
        subtopics = general_cfg["theme_based_search"]["subtopics"]
        t = 0
        for topic in subtopics:
            for i in range(0, nIteraciones):
                query = f'intitle:"{topicoPrincipal}" ("{topic}") after:{new_date} before:{origin_date}'
                url = f"https://news.google.com/rss/search?q={quote_plus(query)}&hl=en-US&gl=US&ceid=US%3Aen"
                feed = feedparser.parse(url)

                while (feed.get("status") != 200 or feed.bozo):
                    time.sleep(5)
                    feed = feedparser.parse(url)

                for entry in feed.entries:
                    dataTitulares["IDtitular"].append(idTitular)
                    dataTitulares["temaBusqueda"].append(topicoPrincipal)
                    idTitular = idTitular + 1
                    dataTitulares["nombreTitular"].append(entry.title)
                    infoMedio = entry.source
                    dataTitulares["nombreMedio"].append(infoMedio["title"])
                    dataTitulares["urlMedio"].append(infoMedio["href"])
                    dataTitulares["enlace"].append(entry.link)
                    dataTitulares["fechaPublicacion"].append(entry.published)
                    dataTitulares["keyWord"].append(topic)

                origin_date = process_time_iteration(
                    origin_date, general_cfg["temporal_search"]["delta"])
                new_date = process_time_iteration(
                    new_date, general_cfg["temporal_search"]["delta"])

                time.sleep(2)
                t = t + 1
        log(ui, "¡Búsqueda completada!")

    log(ui, "Aplicando preprocesado de datos...")

    df = pd.DataFrame(dataTitulares)
    df["nombreTitular"] = df["nombreTitular"].astype(str).str.split(
        " - ", regex=False).str[0]
    df["nombreTitular"] = df["nombreTitular"].astype(str).str.split(
        " | ", regex=False).str[0]

    if (not append):
        Path(f"datasets/{current_dataset}").mkdir(parents=True, exist_ok=True)
    else:
        pastData = pd.read_csv(
            f"datasets/{current_dataset}/titulares.csv")
        df = pd.concat([pastData, df], ignore_index=True)

    df = diagnostico_dataframe(df, current_dataset)

    log(ui, "Elaborando información de los medios...")

    dfNombreMedios = df["nombreMedio"].value_counts().reset_index()
    dfNombreMedios.columns = ["nombreMedio", "frecuenciaMedio"]
    dfNombreMedios = dfNombreMedios.reset_index(names="IDnombreMedio")

    dfUrlMedios = df["urlMedio"].value_counts().reset_index()
    dfUrlMedios.columns = ["urlMedio", "frecuenciaUrl"]
    dfUrlMedios = dfUrlMedios.reset_index(names="IDurlMedio")

    dfPares = df[["urlMedio", "nombreMedio"]].value_counts().reset_index()
    dfPares.columns = ["urlMedio", "nombreMedio", "frecuenciaCombinada"]

    dfPares = dfPares.merge(
        dfUrlMedios,
        on="urlMedio",
        how="left"
    )

    dfPares = dfPares.merge(
        dfNombreMedios,
        on="nombreMedio",
        how="left"
    )

    dfPares = dfPares[[
        "nombreMedio",
        "urlMedio",
        "IDnombreMedio",
        "IDurlMedio",
        "frecuenciaMedio",
        "frecuenciaUrl",
        "frecuenciaCombinada"
    ]]

    dfPares["IDurlMedio"] = "U" + dfPares["IDurlMedio"].astype(str)
    dfPares["IDnombreMedio"] = "N" + dfPares["IDnombreMedio"].astype(str)

    uf = UnionFind()
    for nombre, url in zip(dfPares["IDnombreMedio"], dfPares["IDurlMedio"]):
        uf.union(uf.make_set(nombre), uf.make_set(url))

    grupos = uf.grupos()   # {raiz: [ids del grupo]}

    id_a_num = {}
    for num, ids in enumerate(grupos.values(), start=1):
        for id_ in ids:
            id_a_num[id_] = num

    dfPares["IDmedio"] = dfPares["IDnombreMedio"].map(id_a_num)

    def clave(id_: str) -> tuple[str, int]:
        return (id_[0], int(id_[1:]))

    num_a_etiqueta = {
        num: "-".join(sorted(ids, key=clave))
        for num, ids in enumerate(grupos.values(), start=1)
    }

    dfPares["IDmedio"] = dfPares["IDmedio"].map(num_a_etiqueta)

    log(ui, "Generando ficheros...")

    dfPares.to_csv(
        f"datasets/{current_dataset}/medios-urls.csv", sep=",", index=False, mode="w")

    df.to_csv(f"datasets/{current_dataset}/titulares.csv",
              sep=",", index=False, mode="w")

    log(ui, "¡Completado!")
