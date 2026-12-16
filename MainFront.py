# -*- coding: utf-8 -*-

################################################################################
# Form generated from reading UI file 'WRT(10).ui'
##
# Created by: Qt User Interface Compiler version 6.12.1
##
# WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
                            QMetaObject, QObject, QPoint, QRect,
                            QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
                           QFont, QFontDatabase, QGradient, QIcon,
                           QImage, QKeySequence, QLinearGradient, QPainter,
                           QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDateEdit, QDoubleSpinBox, QFormLayout, QFileDialog,
                               QGroupBox, QHBoxLayout, QLabel, QLineEdit,
                               QMainWindow, QPlainTextEdit, QPushButton, QSizePolicy, QSpacerItem,
                               QSpinBox, QStackedWidget, QTabWidget, QVBoxLayout,
                               QWidget)
from PySide6.QtWebEngineWidgets import QWebEngineView


class Ui_VentanaPrincipal(object):
    def setupUi(self, VentanaPrincipal):
        if not VentanaPrincipal.objectName():
            VentanaPrincipal.setObjectName(u"VentanaPrincipal")
        VentanaPrincipal.resize(1212, 682)
        self.centralwidget = QWidget(VentanaPrincipal)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_2 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setTabPosition(QTabWidget.TabPosition.North)
        self.tabWidget.setTabShape(QTabWidget.TabShape.Rounded)
        self.tabWidget.setIconSize(QSize(16, 16))
        self.tabWidget.setUsesScrollButtons(True)
        self.tabWidget.setDocumentMode(False)
        self.tabWidget.setTabsClosable(False)
        self.tabWidget.setMovable(False)
        self.tabWidget.setTabBarAutoHide(False)
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.verticalLayout = QVBoxLayout(self.tab)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_2 = QLabel(self.tab)
        self.label_2.setObjectName(u"label_2")
        font = QFont()
        font.setFamilies([u"URW Gothic"])
        font.setPointSize(44)
        font.setBold(True)
        font.setItalic(False)
        font.setUnderline(True)
        font.setStrikeOut(False)
        self.label_2.setFont(font)
        self.label_2.setTextFormat(Qt.TextFormat.AutoText)
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_2)

        self.label_3 = QLabel(self.tab)
        self.label_3.setObjectName(u"label_3")
        font1 = QFont()
        font1.setFamilies([u"Ubuntu Sans"])
        font1.setPointSize(20)
        font1.setBold(False)
        self.label_3.setFont(font1)
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_3)

        self.label = QLabel(self.tab)
        self.label.setObjectName(u"label")
        font2 = QFont()
        font2.setFamilies([u"Ubuntu Sans"])
        font2.setPointSize(16)
        font2.setBold(False)
        self.label.setFont(font2)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label)

        self.verticalLayout.setStretch(0, 20)
        self.verticalLayout.setStretch(1, 20)
        self.verticalLayout.setStretch(2, 60)
        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.horizontalLayout = QHBoxLayout(self.tab_2)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.groupBoxBusqueda = QGroupBox(self.tab_2)
        self.groupBoxBusqueda.setObjectName(u"groupBoxBusqueda")
        self.verticalLayoutBusqueda = QVBoxLayout(self.groupBoxBusqueda)
        self.verticalLayoutBusqueda.setObjectName(u"verticalLayoutBusqueda")
        self.labelTema = QLabel(self.groupBoxBusqueda)
        self.labelTema.setObjectName(u"labelTema")

        self.verticalLayoutBusqueda.addWidget(self.labelTema)

        self.lineEditTema = QLineEdit(self.groupBoxBusqueda)
        self.lineEditTema.setObjectName(u"lineEditTema")

        self.verticalLayoutBusqueda.addWidget(self.lineEditTema)

        self.horizontalLayoutOffset = QHBoxLayout()
        self.horizontalLayoutOffset.setObjectName(u"horizontalLayoutOffset")
        self.labelIdOffset = QLabel(self.groupBoxBusqueda)
        self.labelIdOffset.setObjectName(u"labelIdOffset")

        self.horizontalLayoutOffset.addWidget(self.labelIdOffset)

        self.lineEditIdOffset = QLineEdit(self.groupBoxBusqueda)
        self.lineEditIdOffset.setObjectName(u"lineEditIdOffset")

        self.horizontalLayoutOffset.addWidget(self.lineEditIdOffset)

        self.verticalLayoutBusqueda.addLayout(self.horizontalLayoutOffset)

        self.comboBoxModoDocumento = QComboBox(self.groupBoxBusqueda)
        self.comboBoxModoDocumento.addItem("")
        self.comboBoxModoDocumento.addItem("")
        self.comboBoxModoDocumento.setObjectName(u"comboBoxModoDocumento")

        self.verticalLayoutBusqueda.addWidget(self.comboBoxModoDocumento)

        self.stackedWidgetDocumento = QStackedWidget(self.groupBoxBusqueda)
        self.stackedWidgetDocumento.setObjectName(u"stackedWidgetDocumento")
        self.pageNuevoDocumento = QWidget()
        self.pageNuevoDocumento.setObjectName(u"pageNuevoDocumento")
        self.horizontalLayoutNuevo = QHBoxLayout(self.pageNuevoDocumento)
        self.horizontalLayoutNuevo.setObjectName(u"horizontalLayoutNuevo")
        self.labelNombreDocumento = QLabel(self.pageNuevoDocumento)
        self.labelNombreDocumento.setObjectName(u"labelNombreDocumento")

        self.horizontalLayoutNuevo.addWidget(self.labelNombreDocumento)

        self.lineEditNombreDocumento = QLineEdit(self.pageNuevoDocumento)
        self.lineEditNombreDocumento.setObjectName(u"lineEditNombreDocumento")

        self.horizontalLayoutNuevo.addWidget(self.lineEditNombreDocumento)

        self.stackedWidgetDocumento.addWidget(self.pageNuevoDocumento)
        self.pageDocumentoExistente = QWidget()
        self.pageDocumentoExistente.setObjectName(u"pageDocumentoExistente")
        self.horizontalLayoutExistente = QHBoxLayout(
            self.pageDocumentoExistente)
        self.horizontalLayoutExistente.setObjectName(
            u"horizontalLayoutExistente")
        self.pushButtonSeleccionarCsv = QPushButton(
            self.pageDocumentoExistente)
        self.pushButtonSeleccionarCsv.setObjectName(
            u"pushButtonSeleccionarCsv")

        self.horizontalLayoutExistente.addWidget(self.pushButtonSeleccionarCsv)

        self.labelRutaCsv = QLabel(self.pageDocumentoExistente)
        self.labelRutaCsv.setObjectName(u"labelRutaCsv")
        self.labelRutaCsv.setWordWrap(True)

        self.horizontalLayoutExistente.addWidget(self.labelRutaCsv)

        self.stackedWidgetDocumento.addWidget(self.pageDocumentoExistente)

        self.verticalLayoutBusqueda.addWidget(self.stackedWidgetDocumento)

        self.pushButtonBuscar = QPushButton(self.groupBoxBusqueda)
        self.pushButtonBuscar.setObjectName(u"pushButtonBuscar")

        self.verticalLayoutBusqueda.addWidget(self.pushButtonBuscar)

        self.labelValidacion = QLabel(self.groupBoxBusqueda)
        self.labelValidacion.setObjectName(u"labelValidacion")

        self.verticalLayoutBusqueda.addWidget(self.labelValidacion)

        self.plainTextEditValidacion = QPlainTextEdit(self.groupBoxBusqueda)
        self.plainTextEditValidacion.setObjectName(u"plainTextEditValidacion")
        self.plainTextEditValidacion.setReadOnly(True)
        self.plainTextEditValidacion.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.WidgetWidth)

        self.verticalLayoutBusqueda.addWidget(self.plainTextEditValidacion)

        self.horizontalLayout.addWidget(self.groupBoxBusqueda)

        self.widgetZona2 = QWidget(self.tab_2)
        self.widgetZona2.setObjectName(u"widgetZona2")
        self.verticalLayoutZona2 = QVBoxLayout(self.widgetZona2)
        self.verticalLayoutZona2.setObjectName(u"verticalLayoutZona2")
        self.verticalLayoutZona2.setContentsMargins(0, 0, 0, 0)
        self.groupBoxTemporal = QGroupBox(self.widgetZona2)
        self.groupBoxTemporal.setObjectName(u"groupBoxTemporal")
        self.groupBoxTemporal.setCheckable(True)
        self.groupBoxTemporal.setChecked(False)
        self.verticalLayoutTemporal = QVBoxLayout(self.groupBoxTemporal)
        self.verticalLayoutTemporal.setObjectName(u"verticalLayoutTemporal")
        self.formLayoutTemporal = QFormLayout()
        self.formLayoutTemporal.setObjectName(u"formLayoutTemporal")
        self.labelFechaInicial = QLabel(self.groupBoxTemporal)
        self.labelFechaInicial.setObjectName(u"labelFechaInicial")

        self.formLayoutTemporal.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.labelFechaInicial)

        self.dateEditFechaInicial = QDateEdit(self.groupBoxTemporal)
        self.dateEditFechaInicial.setObjectName(u"dateEditFechaInicial")
        self.dateEditFechaInicial.setCalendarPopup(True)

        self.formLayoutTemporal.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.dateEditFechaInicial)

        self.labelIncremento = QLabel(self.groupBoxTemporal)
        self.labelIncremento.setObjectName(u"labelIncremento")

        self.formLayoutTemporal.setWidget(
            1, QFormLayout.ItemRole.LabelRole, self.labelIncremento)

        self.comboBoxIncremento = QComboBox(self.groupBoxTemporal)
        self.comboBoxIncremento.addItem("")
        self.comboBoxIncremento.addItem("")
        self.comboBoxIncremento.addItem("")
        self.comboBoxIncremento.addItem("")
        self.comboBoxIncremento.setObjectName(u"comboBoxIncremento")

        self.formLayoutTemporal.setWidget(
            1, QFormLayout.ItemRole.FieldRole, self.comboBoxIncremento)

        self.labelIteraciones = QLabel(self.groupBoxTemporal)
        self.labelIteraciones.setObjectName(u"labelIteraciones")

        self.formLayoutTemporal.setWidget(
            2, QFormLayout.ItemRole.LabelRole, self.labelIteraciones)

        self.spinBoxIteraciones = QSpinBox(self.groupBoxTemporal)
        self.spinBoxIteraciones.setObjectName(u"spinBoxIteraciones")
        self.spinBoxIteraciones.setMinimum(1)
        self.spinBoxIteraciones.setMaximum(999)
        self.spinBoxIteraciones.setValue(1)

        self.formLayoutTemporal.setWidget(
            2, QFormLayout.ItemRole.FieldRole, self.spinBoxIteraciones)

        self.verticalLayoutTemporal.addLayout(self.formLayoutTemporal)

        self.verticalLayoutZona2.addWidget(self.groupBoxTemporal)

        self.groupBoxSubtemas = QGroupBox(self.widgetZona2)
        self.groupBoxSubtemas.setObjectName(u"groupBoxSubtemas")
        self.groupBoxSubtemas.setCheckable(True)
        self.groupBoxSubtemas.setChecked(False)
        self.verticalLayoutSubtemas = QVBoxLayout(self.groupBoxSubtemas)
        self.verticalLayoutSubtemas.setObjectName(u"verticalLayoutSubtemas")
        self.horizontalLayoutTxt = QHBoxLayout()
        self.horizontalLayoutTxt.setObjectName(u"horizontalLayoutTxt")
        self.pushButtonSeleccionarTxt = QPushButton(self.groupBoxSubtemas)
        self.pushButtonSeleccionarTxt.setObjectName(
            u"pushButtonSeleccionarTxt")

        self.horizontalLayoutTxt.addWidget(self.pushButtonSeleccionarTxt)

        self.labelRutaTxt = QLabel(self.groupBoxSubtemas)
        self.labelRutaTxt.setObjectName(u"labelRutaTxt")
        self.labelRutaTxt.setWordWrap(True)

        self.horizontalLayoutTxt.addWidget(self.labelRutaTxt)

        self.verticalLayoutSubtemas.addLayout(self.horizontalLayoutTxt)

        self.verticalLayoutZona2.addWidget(self.groupBoxSubtemas)

        self.groupBoxListaTemas = QGroupBox(self.widgetZona2)
        self.groupBoxListaTemas.setObjectName(u"groupBoxListaTemas")
        self.verticalLayoutListaTemas = QVBoxLayout(self.groupBoxListaTemas)
        self.verticalLayoutListaTemas.setObjectName(
            u"verticalLayoutListaTemas")
        self.plainTextEditListaTemas = QPlainTextEdit(self.groupBoxListaTemas)
        self.plainTextEditListaTemas.setObjectName(u"plainTextEditListaTemas")
        self.plainTextEditListaTemas.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.plainTextEditListaTemas.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.plainTextEditListaTemas.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.NoWrap)

        self.verticalLayoutListaTemas.addWidget(self.plainTextEditListaTemas)

        self.verticalLayoutZona2.addWidget(self.groupBoxListaTemas)

        self.horizontalLayout.addWidget(self.widgetZona2)

        self.groupBoxEstado = QGroupBox(self.tab_2)
        self.groupBoxEstado.setObjectName(u"groupBoxEstado")
        self.verticalLayoutEstado = QVBoxLayout(self.groupBoxEstado)
        self.verticalLayoutEstado.setObjectName(u"verticalLayoutEstado")
        self.plainTextEditEstado = QPlainTextEdit(self.groupBoxEstado)
        self.plainTextEditEstado.setObjectName(u"plainTextEditEstado")
        self.plainTextEditEstado.setReadOnly(True)
        self.plainTextEditEstado.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.WidgetWidth)

        self.verticalLayoutEstado.addWidget(self.plainTextEditEstado)

        self.horizontalLayout.addWidget(self.groupBoxEstado)

        self.horizontalLayout.setStretch(0, 1)
        self.horizontalLayout.setStretch(1, 1)
        self.horizontalLayout.setStretch(2, 1)
        self.tabWidget.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.horizontalLayoutMedios = QHBoxLayout(self.tab_3)
        self.horizontalLayoutMedios.setObjectName(u"horizontalLayoutMedios")
        self.groupBoxDatasetMedios = QGroupBox(self.tab_3)
        self.groupBoxDatasetMedios.setObjectName(u"groupBoxDatasetMedios")
        self.verticalLayoutDatasetMedios = QVBoxLayout(
            self.groupBoxDatasetMedios)
        self.verticalLayoutDatasetMedios.setObjectName(
            u"verticalLayoutDatasetMedios")
        self.horizontalLayoutSeleccionMedios = QHBoxLayout()
        self.horizontalLayoutSeleccionMedios.setObjectName(
            u"horizontalLayoutSeleccionMedios")
        self.pushButtonSeleccionarDatasetMedios = QPushButton(
            self.groupBoxDatasetMedios)
        self.pushButtonSeleccionarDatasetMedios.setObjectName(
            u"pushButtonSeleccionarDatasetMedios")

        self.horizontalLayoutSeleccionMedios.addWidget(
            self.pushButtonSeleccionarDatasetMedios)

        self.labelRutaDatasetMedios = QLabel(self.groupBoxDatasetMedios)
        self.labelRutaDatasetMedios.setObjectName(u"labelRutaDatasetMedios")
        self.labelRutaDatasetMedios.setWordWrap(True)

        self.horizontalLayoutSeleccionMedios.addWidget(
            self.labelRutaDatasetMedios)

        self.verticalLayoutDatasetMedios.addLayout(
            self.horizontalLayoutSeleccionMedios)

        self.pushButtonAnalizarMedios = QPushButton(self.groupBoxDatasetMedios)
        self.pushButtonAnalizarMedios.setObjectName(
            u"pushButtonAnalizarMedios")

        self.verticalLayoutDatasetMedios.addWidget(
            self.pushButtonAnalizarMedios)

        self.labelValidacionMedios = QLabel(self.groupBoxDatasetMedios)
        self.labelValidacionMedios.setObjectName(u"labelValidacionMedios")

        self.verticalLayoutDatasetMedios.addWidget(self.labelValidacionMedios)

        self.plainTextEditValidacionMedios = QPlainTextEdit(
            self.groupBoxDatasetMedios)
        self.plainTextEditValidacionMedios.setObjectName(
            u"plainTextEditValidacionMedios")
        self.plainTextEditValidacionMedios.setReadOnly(True)
        self.plainTextEditValidacionMedios.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.WidgetWidth)

        self.verticalLayoutDatasetMedios.addWidget(
            self.plainTextEditValidacionMedios)

        self.horizontalLayoutMedios.addWidget(self.groupBoxDatasetMedios)

        self.groupBoxEstadisticasMedios = QGroupBox(self.tab_3)
        self.groupBoxEstadisticasMedios.setObjectName(
            u"groupBoxEstadisticasMedios")
        self.verticalLayoutEstadisticasMedios = QVBoxLayout(
            self.groupBoxEstadisticasMedios)
        self.verticalLayoutEstadisticasMedios.setObjectName(
            u"verticalLayoutEstadisticasMedios")
        self.formLayoutRegistrosMedios = QFormLayout()
        self.formLayoutRegistrosMedios.setObjectName(
            u"formLayoutRegistrosMedios")
        self.labelRegistrosTotalesMediosTitulo = QLabel(
            self.groupBoxEstadisticasMedios)
        self.labelRegistrosTotalesMediosTitulo.setObjectName(
            u"labelRegistrosTotalesMediosTitulo")

        self.formLayoutRegistrosMedios.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.labelRegistrosTotalesMediosTitulo)

        self.labelRegistrosTotalesMedios = QLabel(
            self.groupBoxEstadisticasMedios)
        self.labelRegistrosTotalesMedios.setObjectName(
            u"labelRegistrosTotalesMedios")

        self.formLayoutRegistrosMedios.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.labelRegistrosTotalesMedios)

        self.labelCoincidenciasMediosTitulo = QLabel(
            self.groupBoxEstadisticasMedios)
        self.labelCoincidenciasMediosTitulo.setObjectName(
            u"labelCoincidenciasMediosTitulo")

        self.formLayoutRegistrosMedios.setWidget(
            1, QFormLayout.ItemRole.LabelRole, self.labelCoincidenciasMediosTitulo)

        self.labelCoincidenciasMedios = QLabel(self.groupBoxEstadisticasMedios)
        self.labelCoincidenciasMedios.setObjectName(
            u"labelCoincidenciasMedios")

        self.formLayoutRegistrosMedios.setWidget(
            1, QFormLayout.ItemRole.FieldRole, self.labelCoincidenciasMedios)

        self.labelNulosMediosTitulo = QLabel(self.groupBoxEstadisticasMedios)
        self.labelNulosMediosTitulo.setObjectName(u"labelNulosMediosTitulo")

        self.formLayoutRegistrosMedios.setWidget(
            2, QFormLayout.ItemRole.LabelRole, self.labelNulosMediosTitulo)

        self.labelNulosMedios = QLabel(self.groupBoxEstadisticasMedios)
        self.labelNulosMedios.setObjectName(u"labelNulosMedios")

        self.formLayoutRegistrosMedios.setWidget(
            2, QFormLayout.ItemRole.FieldRole, self.labelNulosMedios)

        self.verticalLayoutEstadisticasMedios.addLayout(
            self.formLayoutRegistrosMedios)

        self.horizontalLayoutValoresMedios = QHBoxLayout()
        self.horizontalLayoutValoresMedios.setObjectName(
            u"horizontalLayoutValoresMedios")
        self.groupBoxInclinacionTemasMedios = QGroupBox(
            self.groupBoxEstadisticasMedios)
        self.groupBoxInclinacionTemasMedios.setObjectName(
            u"groupBoxInclinacionTemasMedios")
        self.verticalLayoutInclinacionTemasMedios = QVBoxLayout(
            self.groupBoxInclinacionTemasMedios)
        self.verticalLayoutInclinacionTemasMedios.setObjectName(
            u"verticalLayoutInclinacionTemasMedios")
        self.plainTextEditInclinacionTemasMedios = QPlainTextEdit(
            self.groupBoxInclinacionTemasMedios)
        self.plainTextEditInclinacionTemasMedios.setObjectName(
            u"plainTextEditInclinacionTemasMedios")
        self.plainTextEditInclinacionTemasMedios.setReadOnly(True)
        self.plainTextEditInclinacionTemasMedios.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.WidgetWidth)

        self.verticalLayoutInclinacionTemasMedios.addWidget(
            self.plainTextEditInclinacionTemasMedios)

        self.horizontalLayoutValoresMedios.addWidget(
            self.groupBoxInclinacionTemasMedios)

        self.groupBoxInclinacionPoliticaMedios = QGroupBox(
            self.groupBoxEstadisticasMedios)
        self.groupBoxInclinacionPoliticaMedios.setObjectName(
            u"groupBoxInclinacionPoliticaMedios")
        self.verticalLayoutInclinacionPoliticaMedios = QVBoxLayout(
            self.groupBoxInclinacionPoliticaMedios)
        self.verticalLayoutInclinacionPoliticaMedios.setObjectName(
            u"verticalLayoutInclinacionPoliticaMedios")
        self.plainTextEditInclinacionPoliticaMedios = QPlainTextEdit(
            self.groupBoxInclinacionPoliticaMedios)
        self.plainTextEditInclinacionPoliticaMedios.setObjectName(
            u"plainTextEditInclinacionPoliticaMedios")
        self.plainTextEditInclinacionPoliticaMedios.setReadOnly(True)
        self.plainTextEditInclinacionPoliticaMedios.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.WidgetWidth)

        self.verticalLayoutInclinacionPoliticaMedios.addWidget(
            self.plainTextEditInclinacionPoliticaMedios)

        self.horizontalLayoutValoresMedios.addWidget(
            self.groupBoxInclinacionPoliticaMedios)

        self.verticalLayoutEstadisticasMedios.addLayout(
            self.horizontalLayoutValoresMedios)

        self.groupBoxOperacionesMedios = QGroupBox(
            self.groupBoxEstadisticasMedios)
        self.groupBoxOperacionesMedios.setObjectName(
            u"groupBoxOperacionesMedios")
        self.horizontalLayoutOperacionesMedios = QHBoxLayout(
            self.groupBoxOperacionesMedios)
        self.horizontalLayoutOperacionesMedios.setObjectName(
            u"horizontalLayoutOperacionesMedios")
        self.pushButtonEliminarNulosMedios = QPushButton(
            self.groupBoxOperacionesMedios)
        self.pushButtonEliminarNulosMedios.setObjectName(
            u"pushButtonEliminarNulosMedios")

        self.horizontalLayoutOperacionesMedios.addWidget(
            self.pushButtonEliminarNulosMedios)

        self.pushButtonPrimeraCoincidenciaMedios = QPushButton(
            self.groupBoxOperacionesMedios)
        self.pushButtonPrimeraCoincidenciaMedios.setObjectName(
            u"pushButtonPrimeraCoincidenciaMedios")

        self.horizontalLayoutOperacionesMedios.addWidget(
            self.pushButtonPrimeraCoincidenciaMedios)

        self.pushButtonUltimaCoincidenciaMedios = QPushButton(
            self.groupBoxOperacionesMedios)
        self.pushButtonUltimaCoincidenciaMedios.setObjectName(
            u"pushButtonUltimaCoincidenciaMedios")

        self.horizontalLayoutOperacionesMedios.addWidget(
            self.pushButtonUltimaCoincidenciaMedios)

        self.verticalLayoutEstadisticasMedios.addWidget(
            self.groupBoxOperacionesMedios)

        self.horizontalLayoutMedios.addWidget(self.groupBoxEstadisticasMedios)

        self.horizontalLayoutMedios.setStretch(0, 1)
        self.horizontalLayoutMedios.setStretch(1, 2)
        self.tabWidget.addTab(self.tab_3, "")
        self.tab_4 = QWidget()
        self.tab_4.setObjectName(u"tab_4")
        self.verticalLayoutEntrenar = QVBoxLayout(self.tab_4)
        self.verticalLayoutEntrenar.setObjectName(u"verticalLayoutEntrenar")
        self.horizontalLayoutDataset = QHBoxLayout()
        self.horizontalLayoutDataset.setObjectName(u"horizontalLayoutDataset")
        self.groupBoxDataset = QGroupBox(self.tab_4)
        self.groupBoxDataset.setObjectName(u"groupBoxDataset")
        self.horizontalLayoutDatasetInner = QHBoxLayout(self.groupBoxDataset)
        self.horizontalLayoutDatasetInner.setObjectName(
            u"horizontalLayoutDatasetInner")
        self.pushButtonSeleccionarDataset = QPushButton(self.groupBoxDataset)
        self.pushButtonSeleccionarDataset.setObjectName(
            u"pushButtonSeleccionarDataset")

        self.horizontalLayoutDatasetInner.addWidget(
            self.pushButtonSeleccionarDataset)

        self.labelRutaDataset = QLabel(self.groupBoxDataset)
        self.labelRutaDataset.setObjectName(u"labelRutaDataset")
        self.labelRutaDataset.setWordWrap(True)

        self.horizontalLayoutDatasetInner.addWidget(self.labelRutaDataset)

        self.horizontalLayoutDataset.addWidget(self.groupBoxDataset)

        self.groupBoxAcciones = QGroupBox(self.tab_4)
        self.groupBoxAcciones.setObjectName(u"groupBoxAcciones")
        self.verticalLayoutAcciones = QVBoxLayout(self.groupBoxAcciones)
        self.verticalLayoutAcciones.setObjectName(u"verticalLayoutAcciones")
        self.pushButtonEntrenarModelo = QPushButton(self.groupBoxAcciones)
        self.pushButtonEntrenarModelo.setObjectName(
            u"pushButtonEntrenarModelo")
        self.pushButtonEntrenarModelo.setMinimumHeight(38)

        self.verticalLayoutAcciones.addWidget(self.pushButtonEntrenarModelo)

        self.labelEstadoEntrenamiento = QLabel(self.groupBoxAcciones)
        self.labelEstadoEntrenamiento.setObjectName(
            u"labelEstadoEntrenamiento")
        self.labelEstadoEntrenamiento.setWordWrap(True)

        self.verticalLayoutAcciones.addWidget(self.labelEstadoEntrenamiento)

        self.horizontalLayoutDataset.addWidget(self.groupBoxAcciones)

        self.verticalLayoutEntrenar.addLayout(self.horizontalLayoutDataset)

        self.tabWidgetConfiguracion = QTabWidget(self.tab_4)
        self.tabWidgetConfiguracion.setObjectName(u"tabWidgetConfiguracion")
        self.tabSeleccion = QWidget()
        self.tabSeleccion.setObjectName(u"tabSeleccion")
        self.layoutSeleccion = QVBoxLayout(self.tabSeleccion)
        self.layoutSeleccion.setObjectName(u"layoutSeleccion")
        self.groupBoxModelos = QGroupBox(self.tabSeleccion)
        self.groupBoxModelos.setObjectName(u"groupBoxModelos")
        self.formLayoutModelos = QFormLayout(self.groupBoxModelos)
        self.formLayoutModelos.setObjectName(u"formLayoutModelos")
        self.labelModeloEmbeddings = QLabel(self.groupBoxModelos)
        self.labelModeloEmbeddings.setObjectName(u"labelModeloEmbeddings")

        self.formLayoutModelos.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.labelModeloEmbeddings)

        self.comboBoxModeloEmbeddings = QComboBox(self.groupBoxModelos)
        self.comboBoxModeloEmbeddings.addItem("")
        self.comboBoxModeloEmbeddings.addItem("")
        self.comboBoxModeloEmbeddings.addItem("")
        self.comboBoxModeloEmbeddings.setObjectName(
            u"comboBoxModeloEmbeddings")

        self.formLayoutModelos.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.comboBoxModeloEmbeddings)

        self.labelModeloLLM = QLabel(self.groupBoxModelos)
        self.labelModeloLLM.setObjectName(u"labelModeloLLM")

        self.formLayoutModelos.setWidget(
            1, QFormLayout.ItemRole.LabelRole, self.labelModeloLLM)

        self.lineEditModeloLLM = QLineEdit(self.groupBoxModelos)
        self.lineEditModeloLLM.setObjectName(u"lineEditModeloLLM")

        self.formLayoutModelos.setWidget(
            1, QFormLayout.ItemRole.FieldRole, self.lineEditModeloLLM)

        self.layoutSeleccion.addWidget(self.groupBoxModelos)

        self.groupBoxAnonimizacion = QGroupBox(self.tabSeleccion)
        self.groupBoxAnonimizacion.setObjectName(u"groupBoxAnonimizacion")
        self.layoutAnonimizacion = QVBoxLayout(self.groupBoxAnonimizacion)
        self.layoutAnonimizacion.setObjectName(u"layoutAnonimizacion")
        self.checkBoxAnonimizarTitulares = QCheckBox(
            self.groupBoxAnonimizacion)
        self.checkBoxAnonimizarTitulares.setObjectName(
            u"checkBoxAnonimizarTitulares")

        self.layoutAnonimizacion.addWidget(self.checkBoxAnonimizarTitulares)

        self.checkBoxEliminarEtiquetasAnonimizadas = QCheckBox(
            self.groupBoxAnonimizacion)
        self.checkBoxEliminarEtiquetasAnonimizadas.setObjectName(
            u"checkBoxEliminarEtiquetasAnonimizadas")

        self.layoutAnonimizacion.addWidget(
            self.checkBoxEliminarEtiquetasAnonimizadas)

        self.layoutSeleccion.addWidget(self.groupBoxAnonimizacion)

        self.groupBoxEmbeddings = QGroupBox(self.tabSeleccion)
        self.groupBoxEmbeddings.setObjectName(u"groupBoxEmbeddings")
        self.layoutEmbeddings = QVBoxLayout(self.groupBoxEmbeddings)
        self.layoutEmbeddings.setObjectName(u"layoutEmbeddings")
        self.checkBoxNormalizarEmbeddings = QCheckBox(self.groupBoxEmbeddings)
        self.checkBoxNormalizarEmbeddings.setObjectName(
            u"checkBoxNormalizarEmbeddings")
        self.checkBoxNormalizarEmbeddings.setChecked(True)

        self.layoutEmbeddings.addWidget(self.checkBoxNormalizarEmbeddings)

        self.layoutSeleccion.addWidget(self.groupBoxEmbeddings)

        self.tabWidgetConfiguracion.addTab(self.tabSeleccion, "")
        self.tabReduccion = QWidget()
        self.tabReduccion.setObjectName(u"tabReduccion")
        self.layoutReduccion = QVBoxLayout(self.tabReduccion)
        self.layoutReduccion.setObjectName(u"layoutReduccion")
        self.groupBoxReduccion = QGroupBox(self.tabReduccion)
        self.groupBoxReduccion.setObjectName(u"groupBoxReduccion")
        self.layoutReduccionInner = QVBoxLayout(self.groupBoxReduccion)
        self.layoutReduccionInner.setObjectName(u"layoutReduccionInner")
        self.formLayoutSelectorReduccion = QFormLayout()
        self.formLayoutSelectorReduccion.setObjectName(
            u"formLayoutSelectorReduccion")
        self.labelAlgoritmoReduccion = QLabel(self.groupBoxReduccion)
        self.labelAlgoritmoReduccion.setObjectName(u"labelAlgoritmoReduccion")

        self.formLayoutSelectorReduccion.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.labelAlgoritmoReduccion)

        self.comboBoxReduccion = QComboBox(self.groupBoxReduccion)
        self.comboBoxReduccion.addItem("")
        self.comboBoxReduccion.addItem("")
        self.comboBoxReduccion.addItem("")
        self.comboBoxReduccion.setObjectName(u"comboBoxReduccion")

        self.formLayoutSelectorReduccion.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.comboBoxReduccion)

        self.layoutReduccionInner.addLayout(self.formLayoutSelectorReduccion)

        self.stackedWidgetReduccion = QStackedWidget(self.groupBoxReduccion)
        self.stackedWidgetReduccion.setObjectName(u"stackedWidgetReduccion")
        self.pageUMAP = QWidget()
        self.pageUMAP.setObjectName(u"pageUMAP")
        self.formLayoutUMAP = QFormLayout(self.pageUMAP)
        self.formLayoutUMAP.setObjectName(u"formLayoutUMAP")
        self.labelUMAPNeighbors = QLabel(self.pageUMAP)
        self.labelUMAPNeighbors.setObjectName(u"labelUMAPNeighbors")

        self.formLayoutUMAP.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.labelUMAPNeighbors)

        self.spinBoxUMAPNeighbors = QSpinBox(self.pageUMAP)
        self.spinBoxUMAPNeighbors.setObjectName(u"spinBoxUMAPNeighbors")
        self.spinBoxUMAPNeighbors.setMaximum(10000)
        self.spinBoxUMAPNeighbors.setValue(15)

        self.formLayoutUMAP.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.spinBoxUMAPNeighbors)

        self.labelUMAPComponents = QLabel(self.pageUMAP)
        self.labelUMAPComponents.setObjectName(u"labelUMAPComponents")

        self.formLayoutUMAP.setWidget(
            1, QFormLayout.ItemRole.LabelRole, self.labelUMAPComponents)

        self.spinBoxUMAPComponents = QSpinBox(self.pageUMAP)
        self.spinBoxUMAPComponents.setObjectName(u"spinBoxUMAPComponents")
        self.spinBoxUMAPComponents.setMaximum(10000)
        self.spinBoxUMAPComponents.setValue(10)

        self.formLayoutUMAP.setWidget(
            1, QFormLayout.ItemRole.FieldRole, self.spinBoxUMAPComponents)

        self.labelUMAPMinDist = QLabel(self.pageUMAP)
        self.labelUMAPMinDist.setObjectName(u"labelUMAPMinDist")

        self.formLayoutUMAP.setWidget(
            2, QFormLayout.ItemRole.LabelRole, self.labelUMAPMinDist)

        self.doubleSpinBoxUMAPMinDist = QDoubleSpinBox(self.pageUMAP)
        self.doubleSpinBoxUMAPMinDist.setObjectName(
            u"doubleSpinBoxUMAPMinDist")
        self.doubleSpinBoxUMAPMinDist.setMaximum(1.000000000000000)
        self.doubleSpinBoxUMAPMinDist.setSingleStep(0.050000000000000)
        self.doubleSpinBoxUMAPMinDist.setValue(0.000000000000000)

        self.formLayoutUMAP.setWidget(
            2, QFormLayout.ItemRole.FieldRole, self.doubleSpinBoxUMAPMinDist)

        self.labelUMAPMetric = QLabel(self.pageUMAP)
        self.labelUMAPMetric.setObjectName(u"labelUMAPMetric")

        self.formLayoutUMAP.setWidget(
            3, QFormLayout.ItemRole.LabelRole, self.labelUMAPMetric)

        self.comboBoxUMAPMetric = QComboBox(self.pageUMAP)
        self.comboBoxUMAPMetric.addItem("")
        self.comboBoxUMAPMetric.addItem("")
        self.comboBoxUMAPMetric.addItem("")
        self.comboBoxUMAPMetric.addItem("")
        self.comboBoxUMAPMetric.setObjectName(u"comboBoxUMAPMetric")

        self.formLayoutUMAP.setWidget(
            3, QFormLayout.ItemRole.FieldRole, self.comboBoxUMAPMetric)

        self.labelUMAPRandomState = QLabel(self.pageUMAP)
        self.labelUMAPRandomState.setObjectName(u"labelUMAPRandomState")

        self.formLayoutUMAP.setWidget(
            4, QFormLayout.ItemRole.LabelRole, self.labelUMAPRandomState)

        self.spinBoxUMAPRandomState = QSpinBox(self.pageUMAP)
        self.spinBoxUMAPRandomState.setObjectName(u"spinBoxUMAPRandomState")
        self.spinBoxUMAPRandomState.setMaximum(2147483647)
        self.spinBoxUMAPRandomState.setValue(42)

        self.formLayoutUMAP.setWidget(
            4, QFormLayout.ItemRole.FieldRole, self.spinBoxUMAPRandomState)

        self.labelUMAPLowMemory = QLabel(self.pageUMAP)
        self.labelUMAPLowMemory.setObjectName(u"labelUMAPLowMemory")

        self.formLayoutUMAP.setWidget(
            5, QFormLayout.ItemRole.LabelRole, self.labelUMAPLowMemory)

        self.checkBoxUMAPLowMemory = QCheckBox(self.pageUMAP)
        self.checkBoxUMAPLowMemory.setObjectName(u"checkBoxUMAPLowMemory")

        self.formLayoutUMAP.setWidget(
            5, QFormLayout.ItemRole.FieldRole, self.checkBoxUMAPLowMemory)

        self.stackedWidgetReduccion.addWidget(self.pageUMAP)
        self.pagePCA = QWidget()
        self.pagePCA.setObjectName(u"pagePCA")
        self.formLayoutPCA = QFormLayout(self.pagePCA)
        self.formLayoutPCA.setObjectName(u"formLayoutPCA")
        self.labelPCAComponents = QLabel(self.pagePCA)
        self.labelPCAComponents.setObjectName(u"labelPCAComponents")

        self.formLayoutPCA.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.labelPCAComponents)

        self.spinBoxPCAComponents = QSpinBox(self.pagePCA)
        self.spinBoxPCAComponents.setObjectName(u"spinBoxPCAComponents")
        self.spinBoxPCAComponents.setMaximum(10000)
        self.spinBoxPCAComponents.setValue(50)

        self.formLayoutPCA.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.spinBoxPCAComponents)

        self.labelPCARandomState = QLabel(self.pagePCA)
        self.labelPCARandomState.setObjectName(u"labelPCARandomState")

        self.formLayoutPCA.setWidget(
            1, QFormLayout.ItemRole.LabelRole, self.labelPCARandomState)

        self.spinBoxPCARandomState = QSpinBox(self.pagePCA)
        self.spinBoxPCARandomState.setObjectName(u"spinBoxPCARandomState")
        self.spinBoxPCARandomState.setMaximum(2147483647)
        self.spinBoxPCARandomState.setValue(42)

        self.formLayoutPCA.setWidget(
            1, QFormLayout.ItemRole.FieldRole, self.spinBoxPCARandomState)

        self.stackedWidgetReduccion.addWidget(self.pagePCA)
        self.pageSinReduccion = QWidget()
        self.pageSinReduccion.setObjectName(u"pageSinReduccion")
        self.layoutSinReduccion = QVBoxLayout(self.pageSinReduccion)
        self.layoutSinReduccion.setObjectName(u"layoutSinReduccion")
        self.labelSinReduccion = QLabel(self.pageSinReduccion)
        self.labelSinReduccion.setObjectName(u"labelSinReduccion")

        self.layoutSinReduccion.addWidget(self.labelSinReduccion)

        self.stackedWidgetReduccion.addWidget(self.pageSinReduccion)

        self.layoutReduccionInner.addWidget(self.stackedWidgetReduccion)

        self.layoutReduccion.addWidget(self.groupBoxReduccion)

        self.tabWidgetConfiguracion.addTab(self.tabReduccion, "")
        self.tabClustering = QWidget()
        self.tabClustering.setObjectName(u"tabClustering")
        self.layoutClustering = QVBoxLayout(self.tabClustering)
        self.layoutClustering.setObjectName(u"layoutClustering")
        self.groupBoxClustering = QGroupBox(self.tabClustering)
        self.groupBoxClustering.setObjectName(u"groupBoxClustering")
        self.layoutClusteringInner = QVBoxLayout(self.groupBoxClustering)
        self.layoutClusteringInner.setObjectName(u"layoutClusteringInner")
        self.formLayoutSelectorClustering = QFormLayout()
        self.formLayoutSelectorClustering.setObjectName(
            u"formLayoutSelectorClustering")
        self.labelAlgoritmoClustering = QLabel(self.groupBoxClustering)
        self.labelAlgoritmoClustering.setObjectName(
            u"labelAlgoritmoClustering")

        self.formLayoutSelectorClustering.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.labelAlgoritmoClustering)

        self.comboBoxClustering = QComboBox(self.groupBoxClustering)
        self.comboBoxClustering.addItem("")
        self.comboBoxClustering.addItem("")
        self.comboBoxClustering.setObjectName(u"comboBoxClustering")

        self.formLayoutSelectorClustering.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.comboBoxClustering)

        self.layoutClusteringInner.addLayout(self.formLayoutSelectorClustering)

        self.stackedWidgetClustering = QStackedWidget(self.groupBoxClustering)
        self.stackedWidgetClustering.setObjectName(u"stackedWidgetClustering")
        self.pageHDBSCAN = QWidget()
        self.pageHDBSCAN.setObjectName(u"pageHDBSCAN")
        self.formLayoutHDBSCAN = QFormLayout(self.pageHDBSCAN)
        self.formLayoutHDBSCAN.setObjectName(u"formLayoutHDBSCAN")
        self.labelHDBMinCluster = QLabel(self.pageHDBSCAN)
        self.labelHDBMinCluster.setObjectName(u"labelHDBMinCluster")

        self.formLayoutHDBSCAN.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.labelHDBMinCluster)

        self.spinBoxHDBMinCluster = QSpinBox(self.pageHDBSCAN)
        self.spinBoxHDBMinCluster.setObjectName(u"spinBoxHDBMinCluster")
        self.spinBoxHDBMinCluster.setMinimum(2)
        self.spinBoxHDBMinCluster.setMaximum(1000000)
        self.spinBoxHDBMinCluster.setValue(20)

        self.formLayoutHDBSCAN.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.spinBoxHDBMinCluster)

        self.labelHDBMinSamples = QLabel(self.pageHDBSCAN)
        self.labelHDBMinSamples.setObjectName(u"labelHDBMinSamples")

        self.formLayoutHDBSCAN.setWidget(
            1, QFormLayout.ItemRole.LabelRole, self.labelHDBMinSamples)

        self.spinBoxHDBMinSamples = QSpinBox(self.pageHDBSCAN)
        self.spinBoxHDBMinSamples.setObjectName(u"spinBoxHDBMinSamples")
        self.spinBoxHDBMinSamples.setMaximum(1000000)
        self.spinBoxHDBMinSamples.setValue(4)

        self.formLayoutHDBSCAN.setWidget(
            1, QFormLayout.ItemRole.FieldRole, self.spinBoxHDBMinSamples)

        self.labelHDBMetric = QLabel(self.pageHDBSCAN)
        self.labelHDBMetric.setObjectName(u"labelHDBMetric")

        self.formLayoutHDBSCAN.setWidget(
            2, QFormLayout.ItemRole.LabelRole, self.labelHDBMetric)

        self.comboBoxHDBMetric = QComboBox(self.pageHDBSCAN)
        self.comboBoxHDBMetric.addItem("")
        self.comboBoxHDBMetric.addItem("")
        self.comboBoxHDBMetric.addItem("")
        self.comboBoxHDBMetric.setObjectName(u"comboBoxHDBMetric")

        self.formLayoutHDBSCAN.setWidget(
            2, QFormLayout.ItemRole.FieldRole, self.comboBoxHDBMetric)

        self.labelHDBSelection = QLabel(self.pageHDBSCAN)
        self.labelHDBSelection.setObjectName(u"labelHDBSelection")

        self.formLayoutHDBSCAN.setWidget(
            3, QFormLayout.ItemRole.LabelRole, self.labelHDBSelection)

        self.comboBoxHDBSelection = QComboBox(self.pageHDBSCAN)
        self.comboBoxHDBSelection.addItem("")
        self.comboBoxHDBSelection.addItem("")
        self.comboBoxHDBSelection.setObjectName(u"comboBoxHDBSelection")

        self.formLayoutHDBSCAN.setWidget(
            3, QFormLayout.ItemRole.FieldRole, self.comboBoxHDBSelection)

        self.stackedWidgetClustering.addWidget(self.pageHDBSCAN)
        self.pageKMeans = QWidget()
        self.pageKMeans.setObjectName(u"pageKMeans")
        self.formLayoutKMeans = QFormLayout(self.pageKMeans)
        self.formLayoutKMeans.setObjectName(u"formLayoutKMeans")
        self.labelKMeansClusters = QLabel(self.pageKMeans)
        self.labelKMeansClusters.setObjectName(u"labelKMeansClusters")

        self.formLayoutKMeans.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.labelKMeansClusters)

        self.spinBoxKMeansClusters = QSpinBox(self.pageKMeans)
        self.spinBoxKMeansClusters.setObjectName(u"spinBoxKMeansClusters")
        self.spinBoxKMeansClusters.setMinimum(1)
        self.spinBoxKMeansClusters.setMaximum(1000000)
        self.spinBoxKMeansClusters.setValue(2)

        self.formLayoutKMeans.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.spinBoxKMeansClusters)

        self.labelKMeansInit = QLabel(self.pageKMeans)
        self.labelKMeansInit.setObjectName(u"labelKMeansInit")

        self.formLayoutKMeans.setWidget(
            1, QFormLayout.ItemRole.LabelRole, self.labelKMeansInit)

        self.comboBoxKMeansInit = QComboBox(self.pageKMeans)
        self.comboBoxKMeansInit.addItem("")
        self.comboBoxKMeansInit.addItem("")
        self.comboBoxKMeansInit.setObjectName(u"comboBoxKMeansInit")

        self.formLayoutKMeans.setWidget(
            1, QFormLayout.ItemRole.FieldRole, self.comboBoxKMeansInit)

        self.labelKMeansRandom = QLabel(self.pageKMeans)
        self.labelKMeansRandom.setObjectName(u"labelKMeansRandom")

        self.formLayoutKMeans.setWidget(
            2, QFormLayout.ItemRole.LabelRole, self.labelKMeansRandom)

        self.spinBoxKMeansRandom = QSpinBox(self.pageKMeans)
        self.spinBoxKMeansRandom.setObjectName(u"spinBoxKMeansRandom")
        self.spinBoxKMeansRandom.setMaximum(2147483647)
        self.spinBoxKMeansRandom.setValue(42)

        self.formLayoutKMeans.setWidget(
            2, QFormLayout.ItemRole.FieldRole, self.spinBoxKMeansRandom)

        self.stackedWidgetClustering.addWidget(self.pageKMeans)

        self.layoutClusteringInner.addWidget(self.stackedWidgetClustering)

        self.layoutClustering.addWidget(self.groupBoxClustering)

        self.tabWidgetConfiguracion.addTab(self.tabClustering, "")
        self.tabVectorizador = QWidget()
        self.tabVectorizador.setObjectName(u"tabVectorizador")
        self.layoutVectorizador = QVBoxLayout(self.tabVectorizador)
        self.layoutVectorizador.setObjectName(u"layoutVectorizador")
        self.groupBoxVectorizador = QGroupBox(self.tabVectorizador)
        self.groupBoxVectorizador.setObjectName(u"groupBoxVectorizador")
        self.formLayoutVectorizador = QFormLayout(self.groupBoxVectorizador)
        self.formLayoutVectorizador.setObjectName(u"formLayoutVectorizador")
        self.labelStopwords = QLabel(self.groupBoxVectorizador)
        self.labelStopwords.setObjectName(u"labelStopwords")

        self.formLayoutVectorizador.setWidget(
            0, QFormLayout.ItemRole.LabelRole, self.labelStopwords)

        self.plainTextEditStopwords = QPlainTextEdit(self.groupBoxVectorizador)
        self.plainTextEditStopwords.setObjectName(u"plainTextEditStopwords")

        self.formLayoutVectorizador.setWidget(
            0, QFormLayout.ItemRole.FieldRole, self.plainTextEditStopwords)

        self.labelNgramMin = QLabel(self.groupBoxVectorizador)
        self.labelNgramMin.setObjectName(u"labelNgramMin")

        self.formLayoutVectorizador.setWidget(
            1, QFormLayout.ItemRole.LabelRole, self.labelNgramMin)

        self.spinBoxNgramMin = QSpinBox(self.groupBoxVectorizador)
        self.spinBoxNgramMin.setObjectName(u"spinBoxNgramMin")
        self.spinBoxNgramMin.setMinimum(1)
        self.spinBoxNgramMin.setMaximum(10)
        self.spinBoxNgramMin.setValue(1)

        self.formLayoutVectorizador.setWidget(
            1, QFormLayout.ItemRole.FieldRole, self.spinBoxNgramMin)

        self.labelNgramMax = QLabel(self.groupBoxVectorizador)
        self.labelNgramMax.setObjectName(u"labelNgramMax")

        self.formLayoutVectorizador.setWidget(
            2, QFormLayout.ItemRole.LabelRole, self.labelNgramMax)

        self.spinBoxNgramMax = QSpinBox(self.groupBoxVectorizador)
        self.spinBoxNgramMax.setObjectName(u"spinBoxNgramMax")
        self.spinBoxNgramMax.setMinimum(1)
        self.spinBoxNgramMax.setMaximum(10)
        self.spinBoxNgramMax.setValue(2)

        self.formLayoutVectorizador.setWidget(
            2, QFormLayout.ItemRole.FieldRole, self.spinBoxNgramMax)

        self.labelLowercase = QLabel(self.groupBoxVectorizador)
        self.labelLowercase.setObjectName(u"labelLowercase")

        self.formLayoutVectorizador.setWidget(
            3, QFormLayout.ItemRole.LabelRole, self.labelLowercase)

        self.checkBoxLowercase = QCheckBox(self.groupBoxVectorizador)
        self.checkBoxLowercase.setObjectName(u"checkBoxLowercase")
        self.checkBoxLowercase.setChecked(True)

        self.formLayoutVectorizador.setWidget(
            3, QFormLayout.ItemRole.FieldRole, self.checkBoxLowercase)

        self.layoutVectorizador.addWidget(self.groupBoxVectorizador)

        self.verticalSpacerVectorizador = QSpacerItem(
            20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutVectorizador.addItem(self.verticalSpacerVectorizador)

        self.tabWidgetConfiguracion.addTab(self.tabVectorizador, "")

        self.verticalLayoutEntrenar.addWidget(self.tabWidgetConfiguracion)

        self.groupBoxValidacionEntrenamiento = QGroupBox(self.tab_4)
        self.groupBoxValidacionEntrenamiento.setObjectName(
            u"groupBoxValidacionEntrenamiento")
        self.layoutValidacionEntrenamiento = QVBoxLayout(
            self.groupBoxValidacionEntrenamiento)
        self.layoutValidacionEntrenamiento.setObjectName(
            u"layoutValidacionEntrenamiento")
        self.plainTextEditValidacionEntrenamiento = QPlainTextEdit(
            self.groupBoxValidacionEntrenamiento)
        self.plainTextEditValidacionEntrenamiento.setObjectName(
            u"plainTextEditValidacionEntrenamiento")
        self.plainTextEditValidacionEntrenamiento.setReadOnly(True)

        self.layoutValidacionEntrenamiento.addWidget(
            self.plainTextEditValidacionEntrenamiento)

        self.verticalLayoutEntrenar.addWidget(
            self.groupBoxValidacionEntrenamiento)

        self.tabWidget.addTab(self.tab_4, "")
        self.tab_5 = QWidget()
        self.tab_5.setObjectName(u"tab_5")
        self.verticalLayoutVisualizacion = QVBoxLayout(self.tab_5)
        self.verticalLayoutVisualizacion.setObjectName(
            u"verticalLayoutVisualizacion")

        # Controles para seleccionar el dataset y alternar las visualizaciones.
        self.horizontalLayoutSeleccionVisualizacion = QHBoxLayout()
        self.horizontalLayoutSeleccionVisualizacion.setObjectName(
            u"horizontalLayoutSeleccionVisualizacion")

        self.pushButtonSeleccionarDatasetVisualizacion = QPushButton(
            self.tab_5)
        self.pushButtonSeleccionarDatasetVisualizacion.setObjectName(
            u"pushButtonSeleccionarDatasetVisualizacion")
        self.pushButtonSeleccionarDatasetVisualizacion.setText(
            "Seleccionar Dataset")

        self.horizontalLayoutSeleccionVisualizacion.addWidget(
            self.pushButtonSeleccionarDatasetVisualizacion)

        self.labelRutaDatasetVisualizacion = QLabel(self.tab_5)
        self.labelRutaDatasetVisualizacion.setObjectName(
            u"labelRutaDatasetVisualizacion")
        self.labelRutaDatasetVisualizacion.setText(
            "Ningún dataset seleccionado")
        self.labelRutaDatasetVisualizacion.setWordWrap(True)

        self.horizontalLayoutSeleccionVisualizacion.addWidget(
            self.labelRutaDatasetVisualizacion, 1)

        self.comboBoxTipoVisualizacion = QComboBox(self.tab_5)
        self.comboBoxTipoVisualizacion.setObjectName(
            u"comboBoxTipoVisualizacion")
        self.comboBoxTipoVisualizacion.setEnabled(False)
        self.comboBoxTipoVisualizacion.setToolTip(
            "Selecciona cualquier archivo PNG o HTML de la carpeta elegida")

        self.horizontalLayoutSeleccionVisualizacion.addWidget(
            self.comboBoxTipoVisualizacion)

        self.verticalLayoutVisualizacion.addLayout(
            self.horizontalLayoutSeleccionVisualizacion)

        self.stackedWidgetVisualizacion = QStackedWidget(self.tab_5)
        self.stackedWidgetVisualizacion.setObjectName(
            u"stackedWidgetVisualizacion")

        self.labelVisualizacionPNG = QLabel(self.stackedWidgetVisualizacion)
        self.labelVisualizacionPNG.setObjectName(u"labelVisualizacionPNG")
        self.labelVisualizacionPNG.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.labelVisualizacionPNG.setScaledContents(True)
        self.labelVisualizacionPNG.setText(
            "Selecciona una carpeta para visualizar sus archivos PNG o HTML")

        self.stackedWidgetVisualizacion.addWidget(self.labelVisualizacionPNG)

        self.webViewDocumentos = QWebEngineView(
            self.stackedWidgetVisualizacion)
        self.webViewDocumentos.setObjectName(u"webViewDocumentos")
        self.stackedWidgetVisualizacion.addWidget(self.webViewDocumentos)

        self.verticalLayoutVisualizacion.addWidget(
            self.stackedWidgetVisualizacion, 1)

        self.labelEstadoVisualizacion = QLabel(self.tab_5)
        self.labelEstadoVisualizacion.setObjectName(
            u"labelEstadoVisualizacion")
        self.labelEstadoVisualizacion.setText("")
        self.verticalLayoutVisualizacion.addWidget(
            self.labelEstadoVisualizacion)

        self.tabWidget.addTab(self.tab_5, "")

        # Pestaña "Evaluador de titulares" (solo interfaz).
        self.tab_6 = QWidget()
        self.tab_6.setObjectName(u"tab_6")
        self.verticalLayoutEvaluador = QVBoxLayout(self.tab_6)
        self.verticalLayoutEvaluador.setObjectName(
            u"verticalLayoutEvaluador")

        # Selección de dataset.
        self.horizontalLayoutSeleccionEvaluador = QHBoxLayout()
        self.horizontalLayoutSeleccionEvaluador.setObjectName(
            u"horizontalLayoutSeleccionEvaluador")
        self.pushButtonSeleccionarDatasetEvaluador = QPushButton(self.tab_6)
        self.pushButtonSeleccionarDatasetEvaluador.setObjectName(
            u"pushButtonSeleccionarDatasetEvaluador")
        self.horizontalLayoutSeleccionEvaluador.addWidget(
            self.pushButtonSeleccionarDatasetEvaluador)

        self.labelRutaDatasetEvaluador = QLabel(self.tab_6)
        self.labelRutaDatasetEvaluador.setObjectName(
            u"labelRutaDatasetEvaluador")
        self.labelRutaDatasetEvaluador.setWordWrap(True)
        self.horizontalLayoutSeleccionEvaluador.addWidget(
            self.labelRutaDatasetEvaluador, 1)

        self.verticalLayoutEvaluador.addLayout(
            self.horizontalLayoutSeleccionEvaluador)

        # Zona central: validación (izquierda) + estadísticas (derecha).
        self.horizontalLayoutZonaEvaluador = QHBoxLayout()
        self.horizontalLayoutZonaEvaluador.setObjectName(
            u"horizontalLayoutZonaEvaluador")

        # Caja de validación.
        self.groupBoxValidacionEvaluador = QGroupBox(self.tab_6)
        self.groupBoxValidacionEvaluador.setObjectName(
            u"groupBoxValidacionEvaluador")
        self.verticalLayoutValidacionEvaluador = QVBoxLayout(
            self.groupBoxValidacionEvaluador)
        self.verticalLayoutValidacionEvaluador.setObjectName(
            u"verticalLayoutValidacionEvaluador")
        self.plainTextEditValidacionEvaluador = QPlainTextEdit(
            self.groupBoxValidacionEvaluador)
        self.plainTextEditValidacionEvaluador.setObjectName(
            u"plainTextEditValidacionEvaluador")
        self.plainTextEditValidacionEvaluador.setReadOnly(True)
        self.plainTextEditValidacionEvaluador.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.WidgetWidth)
        self.verticalLayoutValidacionEvaluador.addWidget(
            self.plainTextEditValidacionEvaluador)

        self.horizontalLayoutZonaEvaluador.addWidget(
            self.groupBoxValidacionEvaluador, 1)

        # Zona de estadísticas.
        self.groupBoxEstadisticasEvaluador = QGroupBox(self.tab_6)
        self.groupBoxEstadisticasEvaluador.setObjectName(
            u"groupBoxEstadisticasEvaluador")
        self.verticalLayoutEstadisticasEvaluador = QVBoxLayout(
            self.groupBoxEstadisticasEvaluador)
        self.verticalLayoutEstadisticasEvaluador.setObjectName(
            u"verticalLayoutEstadisticasEvaluador")

        # --- Evaluación inicial ---
        self.groupBoxEvaluacionInicial = QGroupBox(
            self.groupBoxEstadisticasEvaluador)
        self.groupBoxEvaluacionInicial.setObjectName(
            u"groupBoxEvaluacionInicial")
        self.formLayoutEvaluacionInicial = QFormLayout(
            self.groupBoxEvaluacionInicial)
        self.formLayoutEvaluacionInicial.setObjectName(
            u"formLayoutEvaluacionInicial")

        self.labelNumTitularesIniTitulo = QLabel(
            self.groupBoxEvaluacionInicial)
        self.labelNumTitularesIniTitulo.setObjectName(
            u"labelNumTitularesIniTitulo")
        self.labelNumTitularesIni = QLabel(self.groupBoxEvaluacionInicial)
        self.labelNumTitularesIni.setObjectName(u"labelNumTitularesIni")
        self.formLayoutEvaluacionInicial.addRow(
            self.labelNumTitularesIniTitulo, self.labelNumTitularesIni)

        self.labelNegativosIniTitulo = QLabel(self.groupBoxEvaluacionInicial)
        self.labelNegativosIniTitulo.setObjectName(u"labelNegativosIniTitulo")
        self.labelNegativosIni = QLabel(self.groupBoxEvaluacionInicial)
        self.labelNegativosIni.setObjectName(u"labelNegativosIni")
        self.formLayoutEvaluacionInicial.addRow(
            self.labelNegativosIniTitulo, self.labelNegativosIni)

        self.labelPositivosIniTitulo = QLabel(self.groupBoxEvaluacionInicial)
        self.labelPositivosIniTitulo.setObjectName(u"labelPositivosIniTitulo")
        self.labelPositivosIni = QLabel(self.groupBoxEvaluacionInicial)
        self.labelPositivosIni.setObjectName(u"labelPositivosIni")
        self.formLayoutEvaluacionInicial.addRow(
            self.labelPositivosIniTitulo, self.labelPositivosIni)

        self.labelNeutrosIniTitulo = QLabel(self.groupBoxEvaluacionInicial)
        self.labelNeutrosIniTitulo.setObjectName(u"labelNeutrosIniTitulo")
        self.labelNeutrosIni = QLabel(self.groupBoxEvaluacionInicial)
        self.labelNeutrosIni.setObjectName(u"labelNeutrosIni")
        self.formLayoutEvaluacionInicial.addRow(
            self.labelNeutrosIniTitulo, self.labelNeutrosIni)

        self.labelMediaIniTitulo = QLabel(self.groupBoxEvaluacionInicial)
        self.labelMediaIniTitulo.setObjectName(u"labelMediaIniTitulo")
        self.labelMediaIni = QLabel(self.groupBoxEvaluacionInicial)
        self.labelMediaIni.setObjectName(u"labelMediaIni")
        self.formLayoutEvaluacionInicial.addRow(
            self.labelMediaIniTitulo, self.labelMediaIni)

        self.labelCumplenMinimoIniTitulo = QLabel(
            self.groupBoxEvaluacionInicial)
        self.labelCumplenMinimoIniTitulo.setObjectName(
            u"labelCumplenMinimoIniTitulo")
        self.labelCumplenMinimoIni = QLabel(self.groupBoxEvaluacionInicial)
        self.labelCumplenMinimoIni.setObjectName(u"labelCumplenMinimoIni")
        self.formLayoutEvaluacionInicial.addRow(
            self.labelCumplenMinimoIniTitulo, self.labelCumplenMinimoIni)

        self.verticalLayoutEstadisticasEvaluador.addWidget(
            self.groupBoxEvaluacionInicial)

        # --- Evaluación post-mejora ---
        self.groupBoxEvaluacionPost = QGroupBox(
            self.groupBoxEstadisticasEvaluador)
        self.groupBoxEvaluacionPost.setObjectName(u"groupBoxEvaluacionPost")
        self.formLayoutEvaluacionPost = QFormLayout(
            self.groupBoxEvaluacionPost)
        self.formLayoutEvaluacionPost.setObjectName(
            u"formLayoutEvaluacionPost")

        self.labelNumTitularesPostTitulo = QLabel(self.groupBoxEvaluacionPost)
        self.labelNumTitularesPostTitulo.setObjectName(
            u"labelNumTitularesPostTitulo")
        self.labelNumTitularesPost = QLabel(self.groupBoxEvaluacionPost)
        self.labelNumTitularesPost.setObjectName(u"labelNumTitularesPost")
        self.formLayoutEvaluacionPost.addRow(
            self.labelNumTitularesPostTitulo, self.labelNumTitularesPost)

        self.labelNegativosPostTitulo = QLabel(self.groupBoxEvaluacionPost)
        self.labelNegativosPostTitulo.setObjectName(
            u"labelNegativosPostTitulo")
        self.labelNegativosPost = QLabel(self.groupBoxEvaluacionPost)
        self.labelNegativosPost.setObjectName(u"labelNegativosPost")
        self.formLayoutEvaluacionPost.addRow(
            self.labelNegativosPostTitulo, self.labelNegativosPost)

        self.labelPositivosPostTitulo = QLabel(self.groupBoxEvaluacionPost)
        self.labelPositivosPostTitulo.setObjectName(
            u"labelPositivosPostTitulo")
        self.labelPositivosPost = QLabel(self.groupBoxEvaluacionPost)
        self.labelPositivosPost.setObjectName(u"labelPositivosPost")
        self.formLayoutEvaluacionPost.addRow(
            self.labelPositivosPostTitulo, self.labelPositivosPost)

        self.labelNeutrosPostTitulo = QLabel(self.groupBoxEvaluacionPost)
        self.labelNeutrosPostTitulo.setObjectName(u"labelNeutrosPostTitulo")
        self.labelNeutrosPost = QLabel(self.groupBoxEvaluacionPost)
        self.labelNeutrosPost.setObjectName(u"labelNeutrosPost")
        self.formLayoutEvaluacionPost.addRow(
            self.labelNeutrosPostTitulo, self.labelNeutrosPost)

        self.labelMediaPostTitulo = QLabel(self.groupBoxEvaluacionPost)
        self.labelMediaPostTitulo.setObjectName(u"labelMediaPostTitulo")
        self.labelMediaPost = QLabel(self.groupBoxEvaluacionPost)
        self.labelMediaPost.setObjectName(u"labelMediaPost")
        self.formLayoutEvaluacionPost.addRow(
            self.labelMediaPostTitulo, self.labelMediaPost)

        self.labelCumplenMinimoPostTitulo = QLabel(
            self.groupBoxEvaluacionPost)
        self.labelCumplenMinimoPostTitulo.setObjectName(
            u"labelCumplenMinimoPostTitulo")
        self.labelCumplenMinimoPost = QLabel(self.groupBoxEvaluacionPost)
        self.labelCumplenMinimoPost.setObjectName(u"labelCumplenMinimoPost")
        self.formLayoutEvaluacionPost.addRow(
            self.labelCumplenMinimoPostTitulo, self.labelCumplenMinimoPost)

        self.verticalLayoutEstadisticasEvaluador.addWidget(
            self.groupBoxEvaluacionPost)

        self.verticalLayoutEstadisticasEvaluador.addStretch(1)

        self.horizontalLayoutZonaEvaluador.addWidget(
            self.groupBoxEstadisticasEvaluador, 1)

        self.verticalLayoutEvaluador.addLayout(
            self.horizontalLayoutZonaEvaluador, 1)

        # Botones de acción.
        self.pushButtonEfectuarEvaluacion = QPushButton(self.tab_6)
        self.pushButtonEfectuarEvaluacion.setObjectName(
            u"pushButtonEfectuarEvaluacion")
        self.verticalLayoutEvaluador.addWidget(
            self.pushButtonEfectuarEvaluacion)

        self.pushButtonEfectuarMejora = QPushButton(self.tab_6)
        self.pushButtonEfectuarMejora.setObjectName(
            u"pushButtonEfectuarMejora")
        self.verticalLayoutEvaluador.addWidget(
            self.pushButtonEfectuarMejora)

        # Valor de sentimiento mínimo (debajo de "Efectuar mejora").
        self.horizontalLayoutUmbrales = QHBoxLayout()
        self.horizontalLayoutUmbrales.setObjectName(
            u"horizontalLayoutUmbrales")

        self.labelSentimientoMinimo = QLabel(self.tab_6)
        self.labelSentimientoMinimo.setObjectName(u"labelSentimientoMinimo")
        self.horizontalLayoutUmbrales.addWidget(self.labelSentimientoMinimo)

        self.doubleSpinBoxSentimientoMinimo = QDoubleSpinBox(self.tab_6)
        self.doubleSpinBoxSentimientoMinimo.setObjectName(
            u"doubleSpinBoxSentimientoMinimo")
        self.doubleSpinBoxSentimientoMinimo.setDecimals(1)
        self.doubleSpinBoxSentimientoMinimo.setMinimum(0.0)
        self.doubleSpinBoxSentimientoMinimo.setMaximum(1.0)
        self.doubleSpinBoxSentimientoMinimo.setSingleStep(0.1)
        self.doubleSpinBoxSentimientoMinimo.setValue(0.8)
        self.horizontalLayoutUmbrales.addWidget(
            self.doubleSpinBoxSentimientoMinimo)

        self.horizontalLayoutUmbrales.addStretch(1)

        self.verticalLayoutEvaluador.addLayout(self.horizontalLayoutUmbrales)

        # Checkbox de eliminación tras la mejora.
        self.checkBoxEliminarNoCumplen = QCheckBox(self.tab_6)
        self.checkBoxEliminarNoCumplen.setObjectName(
            u"checkBoxEliminarNoCumplen")
        self.verticalLayoutEvaluador.addWidget(
            self.checkBoxEliminarNoCumplen)

        self.tabWidget.addTab(self.tab_6, "")

        self.horizontalLayout_2.addWidget(self.tabWidget)

        VentanaPrincipal.setCentralWidget(self.centralwidget)

        self.retranslateUi(VentanaPrincipal)
        self.comboBoxModoDocumento.currentIndexChanged.connect(
            self.stackedWidgetDocumento.setCurrentIndex)
        self.comboBoxReduccion.currentIndexChanged.connect(
            self.stackedWidgetReduccion.setCurrentIndex)
        self.comboBoxClustering.currentIndexChanged.connect(
            self.stackedWidgetClustering.setCurrentIndex)
        self.pushButtonSeleccionarDatasetVisualizacion.clicked.connect(
            self.seleccionar_dataset_visualizacion)
        self.comboBoxTipoVisualizacion.currentIndexChanged.connect(
            self.mostrar_visualizacion_dataset)

        self.tabWidget.setCurrentIndex(1)
        self.stackedWidgetDocumento.setCurrentIndex(0)

        QMetaObject.connectSlotsByName(VentanaPrincipal)
    # setupUi

    def retranslateUi(self, VentanaPrincipal):
        VentanaPrincipal.setWindowTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Wille-AM Research Tool", None))
        self.label_2.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"\u00a1Bienvenido a Wille-AM Research Tool!", None))
        self.label_3.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"<html><head/><body><p>Para poder comenzar a visualizar titulares y formar argumentos para</p><p>Wille-AM talk, sigue los sigueintes pasos:</p></body></html>", None))
        self.label.setText(QCoreApplication.translate("VentanaPrincipal", u"<html><head/><body><p align=\"center\">1. Crea un dataset con titulares obtenidos de Google News seg\u00fan los criterios </p><p align=\"center\">de b\u00fasqueda que quieras establecer.</p><p align=\"center\">2. Opcionalmente, puedes obtener informaci\u00f3n adicional sobre los medios que</p><p align=\"center\">aparecen en un dataset a trav\u00e9s del analizador de medios. (MediaBiasFactCheck)</p><p align=\"center\">3. Entrena tu propio modelo de Bertopic para agrupar</p><p align=\"center\">titulares y formar argumentos utilizables en Wille-AM Talk.</p><p align=\"center\">4. Visualiza graficamente el agrupamiento en temas de Bertopic, \u00bfno te convencen? </p><p align=\"center\">\u00a1Pues reentrena el modelo con otros param\u00e9tros las veces que quieras hasta que est\u00e9s satisfecho!</p></body></html>", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(
            self.tab), QCoreApplication.translate("VentanaPrincipal", u"Quickstart", None))
        self.groupBoxBusqueda.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"B\u00fasqueda general", None))
        self.labelTema.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Tema principal:", None))
        self.lineEditTema.setPlaceholderText(QCoreApplication.translate(
            "VentanaPrincipal", u"Escribe el tema principal de la b\u00fasqueda", None))
        self.labelIdOffset.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"ID offset:", None))
        self.lineEditIdOffset.setText(
            QCoreApplication.translate("VentanaPrincipal", u"0", None))
        self.lineEditIdOffset.setPlaceholderText(QCoreApplication.translate(
            "VentanaPrincipal", u"Solo n\u00fameros", None))
        self.comboBoxModoDocumento.setItemText(
            0, QCoreApplication.translate("VentanaPrincipal", u"Nuevo dataset", None))
        self.comboBoxModoDocumento.setItemText(1, QCoreApplication.translate(
            "VentanaPrincipal", u"A\u00f1adir a dataset existente", None))

        self.labelNombreDocumento.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Nombre del dataset:", None))
        self.lineEditNombreDocumento.setPlaceholderText(QCoreApplication.translate(
            "VentanaPrincipal", u"Introduce el nombre aqu\u00ed", None))
        self.pushButtonSeleccionarCsv.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Seleccionar dataset...", None))
        self.labelRutaCsv.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Ning\u00fan archivo seleccionado", None))
        self.pushButtonBuscar.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Efectuar b\u00fasqueda", None))
        self.labelValidacion.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Validaci\u00f3n:", None))
        self.groupBoxTemporal.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"B\u00fasqueda Temporal", None))
        self.labelFechaInicial.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Fecha inicial:", None))
        self.dateEditFechaInicial.setDisplayFormat(
            QCoreApplication.translate("VentanaPrincipal", u"dd/MM/yyyy", None))
        self.labelIncremento.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Incremento:", None))
        self.comboBoxIncremento.setItemText(
            0, QCoreApplication.translate("VentanaPrincipal", u"D\u00edas", None))
        self.comboBoxIncremento.setItemText(
            1, QCoreApplication.translate("VentanaPrincipal", u"Semanas", None))
        self.comboBoxIncremento.setItemText(
            2, QCoreApplication.translate("VentanaPrincipal", u"Meses", None))
        self.comboBoxIncremento.setItemText(
            3, QCoreApplication.translate("VentanaPrincipal", u"A\u00f1os", None))

        self.labelIteraciones.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Iteraciones:", None))
        self.groupBoxSubtemas.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"B\u00fasqueda por subtemas", None))
        self.pushButtonSeleccionarTxt.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Seleccionar TXT...", None))
        self.labelRutaTxt.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Ning\u00fan archivo seleccionado", None))
        self.groupBoxListaTemas.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Lista de temas (Cada tema es una fila)", None))
        self.plainTextEditListaTemas.setPlaceholderText(QCoreApplication.translate(
            "VentanaPrincipal", u"Escribe un tema por fila...", None))
        self.groupBoxEstado.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Estado", None))
        self.plainTextEditEstado.setPlaceholderText(QCoreApplication.translate(
            "VentanaPrincipal", u"Aqu\u00ed aparecer\u00e1 el progreso de la b\u00fasqueda...", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate(
            "VentanaPrincipal", u"Crear dataset de titulares", None))
        self.groupBoxDatasetMedios.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Dataset a analizar", None))
        self.pushButtonSeleccionarDatasetMedios.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Seleccionar dataset...", None))
        self.labelRutaDatasetMedios.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Ning\u00fan dataset seleccionado", None))
        self.pushButtonAnalizarMedios.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Analizar medios", None))
        self.labelValidacionMedios.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Validaci\u00f3n:", None))
        self.groupBoxEstadisticasMedios.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Estad\u00edsticas del dataset", None))
        self.labelRegistrosTotalesMediosTitulo.setText(
            QCoreApplication.translate("VentanaPrincipal", u"Registros totales:", None))
        self.labelRegistrosTotalesMedios.setText(
            QCoreApplication.translate("VentanaPrincipal", u"\u2013", None))
        self.labelCoincidenciasMediosTitulo.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"De los cuales coincidencias:", None))
        self.labelCoincidenciasMedios.setText(
            QCoreApplication.translate("VentanaPrincipal", u"\u2013", None))
        self.labelNulosMediosTitulo.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"De los cuales nulos:", None))
        self.labelNulosMedios.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"\u2013", None))
        self.groupBoxInclinacionTemasMedios.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Valores de inclinaci\u00f3n tem\u00e1tica", None))
        self.groupBoxInclinacionPoliticaMedios.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Valores de inclinaci\u00f3n pol\u00edtica", None))
        self.groupBoxOperacionesMedios.setTitle(
            QCoreApplication.translate("VentanaPrincipal", u"Operaciones", None))
        self.pushButtonEliminarNulosMedios.setText(
            QCoreApplication.translate("VentanaPrincipal", u"Eliminar nulos", None))
        self.pushButtonPrimeraCoincidenciaMedios.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Reducir a primera coincidencia", None))
        self.pushButtonUltimaCoincidenciaMedios.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Reducir a \u00faltima coincidencia", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate(
            "VentanaPrincipal", u"Analizador de medios", None))
        self.groupBoxDataset.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Dataset de entrenamiento", None))
        self.pushButtonSeleccionarDataset.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Seleccionar dataset...", None))
        self.labelRutaDataset.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Ning\u00fan dataset seleccionado", None))
        self.groupBoxAcciones.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Entrenamiento", None))
        self.pushButtonEntrenarModelo.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Entrenar modelo BERTopic", None))
        self.labelEstadoEntrenamiento.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Haz click para validar y entrenar el modelo.", None))
        self.groupBoxModelos.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Selecci\u00f3n de modelos", None))
        self.labelModeloEmbeddings.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Modelo de embeddings:", None))
        self.comboBoxModeloEmbeddings.setItemText(0, QCoreApplication.translate(
            "VentanaPrincipal", u"BAAI/bge-base-en-v1.5", None))
        self.comboBoxModeloEmbeddings.setItemText(1, QCoreApplication.translate(
            "VentanaPrincipal", u"BAAI/bge-small-en-v1.5", None))
        self.comboBoxModeloEmbeddings.setItemText(2, QCoreApplication.translate(
            "VentanaPrincipal", u"sentence-transformers/all-mpnet-base-v2", None))

        self.labelModeloLLM.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Modelo LLM:", None))
        self.lineEditModeloLLM.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"qwen3:8b", None))
        self.groupBoxAnonimizacion.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Anonimizaci\u00f3n", None))
        self.checkBoxAnonimizarTitulares.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Anonimizar titulares", None))
        self.checkBoxEliminarEtiquetasAnonimizadas.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Eliminar etiquetas anonimizadas", None))
        self.groupBoxEmbeddings.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Configuraci\u00f3n de embeddings", None))
        self.checkBoxNormalizarEmbeddings.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Normalizar embeddings", None))
        self.tabWidgetConfiguracion.setTabText(self.tabWidgetConfiguracion.indexOf(
            self.tabSeleccion), QCoreApplication.translate("VentanaPrincipal", u"Modelos y opciones", None))
        self.groupBoxReduccion.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Algoritmo de reducci\u00f3n dimensional", None))
        self.labelAlgoritmoReduccion.setText(
            QCoreApplication.translate("VentanaPrincipal", u"Algoritmo:", None))
        self.comboBoxReduccion.setItemText(
            0, QCoreApplication.translate("VentanaPrincipal", u"UMAP", None))
        self.comboBoxReduccion.setItemText(
            1, QCoreApplication.translate("VentanaPrincipal", u"PCA", None))
        self.comboBoxReduccion.setItemText(
            2, QCoreApplication.translate("VentanaPrincipal", u"Ninguna", None))

        self.labelUMAPNeighbors.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"n_neighbors:", None))
        self.labelUMAPComponents.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"n_components:", None))
        self.labelUMAPMinDist.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"min_dist:", None))
        self.labelUMAPMetric.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"metric:", None))
        self.comboBoxUMAPMetric.setItemText(
            0, QCoreApplication.translate("VentanaPrincipal", u"cosine", None))
        self.comboBoxUMAPMetric.setItemText(
            1, QCoreApplication.translate("VentanaPrincipal", u"euclidean", None))
        self.comboBoxUMAPMetric.setItemText(
            2, QCoreApplication.translate("VentanaPrincipal", u"manhattan", None))
        self.comboBoxUMAPMetric.setItemText(
            3, QCoreApplication.translate("VentanaPrincipal", u"correlation", None))

        self.labelUMAPRandomState.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"random_state:", None))
        self.labelUMAPLowMemory.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"low_memory:", None))
        self.checkBoxUMAPLowMemory.setText(
            QCoreApplication.translate("VentanaPrincipal", u"Activado", None))
        self.labelPCAComponents.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"n_components:", None))
        self.labelPCARandomState.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"random_state:", None))
        self.labelSinReduccion.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"No se aplicar\u00e1 reducci\u00f3n dimensional.", None))
        self.tabWidgetConfiguracion.setTabText(self.tabWidgetConfiguracion.indexOf(
            self.tabReduccion), QCoreApplication.translate("VentanaPrincipal", u"Reducci\u00f3n dimensional", None))
        self.groupBoxClustering.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Algoritmo de clustering", None))
        self.labelAlgoritmoClustering.setText(
            QCoreApplication.translate("VentanaPrincipal", u"Algoritmo:", None))
        self.comboBoxClustering.setItemText(
            0, QCoreApplication.translate("VentanaPrincipal", u"HDBSCAN", None))
        self.comboBoxClustering.setItemText(
            1, QCoreApplication.translate("VentanaPrincipal", u"KMeans", None))

        self.labelHDBMinCluster.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"min_cluster_size:", None))
        self.labelHDBMinSamples.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"min_samples:", None))
        self.labelHDBMetric.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"metric:", None))
        self.comboBoxHDBMetric.setItemText(
            0, QCoreApplication.translate("VentanaPrincipal", u"euclidean", None))
        self.comboBoxHDBMetric.setItemText(
            1, QCoreApplication.translate("VentanaPrincipal", u"manhattan", None))
        self.comboBoxHDBMetric.setItemText(
            2, QCoreApplication.translate("VentanaPrincipal", u"cosine", None))

        self.labelHDBSelection.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"cluster_selection_method:", None))
        self.comboBoxHDBSelection.setItemText(
            0, QCoreApplication.translate("VentanaPrincipal", u"leaf", None))
        self.comboBoxHDBSelection.setItemText(
            1, QCoreApplication.translate("VentanaPrincipal", u"eom", None))

        self.labelKMeansClusters.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"n_clusters:", None))
        self.labelKMeansInit.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"init:", None))
        self.comboBoxKMeansInit.setItemText(
            0, QCoreApplication.translate("VentanaPrincipal", u"k-means++", None))
        self.comboBoxKMeansInit.setItemText(
            1, QCoreApplication.translate("VentanaPrincipal", u"random", None))

        self.labelKMeansRandom.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"random_state:", None))
        self.tabWidgetConfiguracion.setTabText(self.tabWidgetConfiguracion.indexOf(
            self.tabClustering), QCoreApplication.translate("VentanaPrincipal", u"Clustering", None))
        self.groupBoxVectorizador.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Configuraci\u00f3n del vectorizador", None))
        self.labelStopwords.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Stopwords personalizadas (una por l\u00ednea):", None))
        self.plainTextEditStopwords.setPlainText(QCoreApplication.translate(
            "VentanaPrincipal", u"", None))
        self.labelNgramMin.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"ngram_range m\u00ednimo:", None))
        self.labelNgramMax.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"ngram_range m\u00e1ximo:", None))
        self.labelLowercase.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"lowercase:", None))
        self.checkBoxLowercase.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Convertir a min\u00fasculas", None))
        self.tabWidgetConfiguracion.setTabText(self.tabWidgetConfiguracion.indexOf(
            self.tabVectorizador), QCoreApplication.translate("VentanaPrincipal", u"Vectorizador", None))
        self.groupBoxValidacionEntrenamiento.setTitle(
            QCoreApplication.translate("VentanaPrincipal", u"Validaci\u00f3n", None))
        self.plainTextEditValidacionEntrenamiento.setPlaceholderText(QCoreApplication.translate(
            "VentanaPrincipal", u"Aqu\u00ed se mostrar\u00e1n errores de configuraci\u00f3n, validaciones del dataset y el resultado del entrenamiento...", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_4), QCoreApplication.translate(
            "VentanaPrincipal", u"Entrenar modelo de Bertopic", None))

        self.tabWidget.setTabText(self.tabWidget.indexOf(
            self.tab_5), QCoreApplication.translate("VentanaPrincipal", u"Visualizar datos", None))

        # Evaluador de titulares
        self.tabWidget.setTabText(self.tabWidget.indexOf(
            self.tab_6), QCoreApplication.translate("VentanaPrincipal", u"Evaluador de titulares", None))
        self.pushButtonSeleccionarDatasetEvaluador.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Seleccionar dataset", None))
        self.labelRutaDatasetEvaluador.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Ning\u00fan dataset seleccionado", None))
        self.groupBoxValidacionEvaluador.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Validaci\u00f3n", None))
        self.plainTextEditValidacionEvaluador.setPlaceholderText(QCoreApplication.translate(
            "VentanaPrincipal", u"Aqu\u00ed se mostrar\u00e1n los mensajes de validaci\u00f3n...", None))
        self.pushButtonEfectuarEvaluacion.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Efectuar evaluaci\u00f3n", None))
        self.pushButtonEfectuarMejora.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Efectuar mejora", None))
        self.labelSentimientoMinimo.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Valor de sentimiento m\u00ednimo:", None))
        self.checkBoxEliminarNoCumplen.setText(QCoreApplication.translate(
            "VentanaPrincipal", u"Eliminar titulares que no cumplan el m\u00ednimo tras mejora", None))

        # Estadísticas
        self.groupBoxEstadisticasEvaluador.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Estad\u00edsticas", None))
        self.groupBoxEvaluacionInicial.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Evaluaci\u00f3n inicial", None))
        self.groupBoxEvaluacionPost.setTitle(QCoreApplication.translate(
            "VentanaPrincipal", u"Evaluaci\u00f3n post-mejora", None))

        # Textos de las filas (iguales en ambos apartados) y valores por defecto.
        titulos = (
            u"N\u00famero de titulares:",
            u"Titulares con sentimiento negativo:",
            u"Titulares con sentimiento positivo:",
            u"Titulares con sentimiento neutro:",
            u"Media de sentimiento del dataset:",
            u"Titulares que cumplen el sentimiento m\u00ednimo:",
        )
        etiquetas_titulo = (
            (self.labelNumTitularesIniTitulo, self.labelNumTitularesPostTitulo),
            (self.labelNegativosIniTitulo, self.labelNegativosPostTitulo),
            (self.labelPositivosIniTitulo, self.labelPositivosPostTitulo),
            (self.labelNeutrosIniTitulo, self.labelNeutrosPostTitulo),
            (self.labelMediaIniTitulo, self.labelMediaPostTitulo),
            (self.labelCumplenMinimoIniTitulo, self.labelCumplenMinimoPostTitulo),
        )
        etiquetas_valor = (
            (self.labelNumTitularesIni, self.labelNumTitularesPost),
            (self.labelNegativosIni, self.labelNegativosPost),
            (self.labelPositivosIni, self.labelPositivosPost),
            (self.labelNeutrosIni, self.labelNeutrosPost),
            (self.labelMediaIni, self.labelMediaPost),
            (self.labelCumplenMinimoIni, self.labelCumplenMinimoPost),
        )
        for texto, par_titulo, par_valor in zip(titulos, etiquetas_titulo, etiquetas_valor):
            for etiqueta in par_titulo:
                etiqueta.setText(QCoreApplication.translate(
                    "VentanaPrincipal", texto, None))
            for etiqueta in par_valor:
                etiqueta.setText(QCoreApplication.translate(
                    "VentanaPrincipal", u"\u2013", None))
    # retranslateUi

    def seleccionar_dataset_visualizacion(self):
        """Selecciona una carpeta y añade todos sus PNG y HTML al selector."""
        import os

        carpeta = QFileDialog.getExistingDirectory(
            None,
            "Seleccionar carpeta del dataset",
            "datasets"
        )

        if not carpeta:
            return

        self.labelRutaDatasetVisualizacion.setText(carpeta)
        self.labelEstadoVisualizacion.clear()

        # Se muestran todos los PNG y HTML que estén directamente en la carpeta.
        archivos = sorted(
            (nombre for nombre in os.listdir(carpeta)
             if os.path.isfile(os.path.join(carpeta, nombre))
             and os.path.splitext(nombre)[1].lower() in (".png", ".html", ".htm")),
            key=str.casefold
        )

        self.comboBoxTipoVisualizacion.blockSignals(True)
        self.comboBoxTipoVisualizacion.clear()
        for nombre in archivos:
            ruta = os.path.join(carpeta, nombre)
            tipo = "PNG" if os.path.splitext(
                nombre)[1].lower() == ".png" else "HTML"
            self.comboBoxTipoVisualizacion.addItem(f"{nombre} ({tipo})", ruta)
        self.comboBoxTipoVisualizacion.blockSignals(False)

        if not archivos:
            self.comboBoxTipoVisualizacion.setEnabled(False)
            self.labelVisualizacionPNG.clear()
            self.labelVisualizacionPNG.setText(
                "No se encontraron archivos PNG o HTML en la carpeta seleccionada."
            )
            self.stackedWidgetVisualizacion.setCurrentWidget(
                self.labelVisualizacionPNG
            )
            self.labelEstadoVisualizacion.setText(
                "La carpeta no contiene visualizaciones disponibles."
            )
            return

        self.comboBoxTipoVisualizacion.setEnabled(True)
        self.comboBoxTipoVisualizacion.setCurrentIndex(0)
        self.mostrar_visualizacion_dataset(0)

    def mostrar_visualizacion_dataset(self, indice):
        """Carga el archivo PNG o HTML seleccionado."""
        ruta = self.comboBoxTipoVisualizacion.itemData(indice)
        if not ruta:
            return

        import os

        if not os.path.isfile(ruta):
            self.labelEstadoVisualizacion.setText(
                f"No se encuentra el archivo: {ruta}"
            )
            return

        if ruta.lower().endswith(".png"):
            pixmap = QPixmap(ruta)
            if pixmap.isNull():
                self.labelEstadoVisualizacion.setText(
                    "No se pudo cargar la imagen PNG."
                )
                return

            self.labelVisualizacionPNG.setPixmap(pixmap)
            self.labelVisualizacionPNG.setText("")
            self.stackedWidgetVisualizacion.setCurrentWidget(
                self.labelVisualizacionPNG
            )

        elif ruta.lower().endswith((".html", ".htm")):
            self.webViewDocumentos.load(
                QUrl.fromLocalFile(os.path.abspath(ruta)))
            self.stackedWidgetVisualizacion.setCurrentWidget(
                self.webViewDocumentos
            )

        self.labelEstadoVisualizacion.clear()
