import pandas as pd
from utils import load_json


def searchJSON(nombre: str, database: list[dict]):
    coincidencias = {
        "ID": [],
        "nombreCoincidencia": [],
        "temas": [],
        "politica": [],
        "factual": [],
        "credi": []
    }
    for dic in database:
        if nombre in dic["Source"]:
            coincidencias["ID"].append(dic["Source ID#"])
            coincidencias["nombreCoincidencia"].append(dic["Source"])
            coincidencias["temas"].append(dic["Bias"])
            coincidencias["politica"].append(dic["Political Bias"])
            coincidencias["factual"].append(dic["Factual Score"])
            coincidencias["credi"].append(dic["Credibility"])

    return coincidencias


def appendValues(data: dict, IDmedio, nombreMedio, coincidencia, nombreCoincidencia, inclinacionTemas, inclinacionPolitica, indiceReportajeFactual, credibilidad):
    data["IDmedio"].append(IDmedio)
    data["nombreMedio"].append(nombreMedio)
    data["coincidencia"].append(coincidencia)
    data["nombreCoincidencia"].append(nombreCoincidencia)
    data["inclinacionTemas"].append(inclinacionTemas)
    data["inclinacionPolitica"].append(inclinacionPolitica)
    data["indiceReportajeFactual"].append(indiceReportajeFactual)
    data["credibilidad"].append(credibilidad)


def processSearch(dataset):

    mbfcDatabase = load_json("mbfc_datos.json")

    if (mbfcDatabase == None):
        return

    dfMedios = pd.read_csv(f"datasets/{dataset}/medios-urls.csv", sep=",")
    dfMedios = dfMedios[["nombreMedio", "IDmedio"]].drop_duplicates()

    dictMedios = (  # Agrupa los nombres con el mismo ID en una lista
        dfMedios.groupby("IDmedio")["nombreMedio"]
        .agg(list)
        .reset_index()
        .rename(columns={"nombreMedio": "Nombres"})
        .to_dict(orient="records")
    )

    data = {
        "IDmedio": [],
        "nombreMedio": [],
        "coincidencia": [],
        "nombreCoincidencia": [],
        "inclinacionTemas": [],
        "inclinacionPolitica": [],
        "indiceReportajeFactual": [],
        "credibilidad": []
    }

    for entry in dictMedios:
        for nombreMedio in entry["Nombres"]:
            c = searchJSON(nombreMedio, mbfcDatabase)
            if (len(c["ID"]) == 0):
                appendValues(
                    data, entry["IDmedio"], nombreMedio, None, None, None, None, None, None)
            else:
                for i in range(0, len(c["ID"])):
                    appendValues(data, entry["IDmedio"], nombreMedio, c["ID"][i], c["nombreCoincidencia"]
                                 [i], c["temas"][i], c["politica"][i], c["factual"][i], c["credi"][i])

    finalDF = pd.DataFrame(data)
    finalDF.to_csv(
        f"datasets/{dataset}/infoMBFC_medios.csv", sep=",", index=False)

    conteoInclTem = finalDF["inclinacionTemas"].value_counts()
    lista_incT = list(conteoInclTem.items())
    conteoInclPol = finalDF["inclinacionPolitica"].value_counts()
    lista_incP = list(conteoInclPol.items())
    return len(finalDF), len(finalDF) - finalDF["coincidencia"].isnull().sum(), finalDF["coincidencia"].isnull().sum(), lista_incT, lista_incP
