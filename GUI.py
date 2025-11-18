import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from CONTROLLER import Controller


class MainWindow(QMainWindow):
    """Ventana principal de la aplicación con sistema de navegación"""
    
    def __init__(self):
        """Inicializa la ventana principal con todos sus componentes"""
        super().__init__()
        # Instanciar el controlador
        self.controller = Controller()
        self.init_ui()
        self.aplicar_estilo()
        
    def init_ui(self):
        """Configura la interfaz gráfica de usuario"""
        self.setWindowTitle('Sistema de Información Hospitalaria')
        self.setGeometry(50, 50, 1400, 900)
        self.setMinimumSize(1200, 800)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal - Vertical
        main_layout = QVBoxLayout()
        main_layout.setSpacing(8)
        main_layout.setContentsMargins(5, 5, 5, 5)
        central_widget.setLayout(main_layout)
        
        # Header (siempre visible)
        header = self.create_header()
        main_layout.addWidget(header)
        
        # Stack de pantallas (las que cambian)
        self.stack = QStackedWidget()
        main_layout.addWidget(self.stack, 1)
        
        # Crear las diferentes pantallas
        self.screen_principal = self.create_screen_principal()
        self.screen_opcion1 = self.create_screen_opcion1()
        self.screen_opcion2 = self.create_screen_opcion2()
        
        # Agregar pantallas al stack
        self.stack.addWidget(self.screen_principal)  # índice 0
        self.stack.addWidget(self.screen_opcion1)    # índice 1
        self.stack.addWidget(self.screen_opcion2)    # índice 2
        
        # Mostrar pantalla principal al inicio
        self.stack.setCurrentIndex(0)
        
    def create_header(self):
        """Crea el encabezado de la aplicación"""
        header = QFrame()
        header.setObjectName("header")
        layout = QHBoxLayout()
        layout.setContentsMargins(10, 5, 10, 5)
        
        title = QLabel("Sistema de Información Hospitalaria")
        title.setObjectName("title")
        layout.addWidget(title)
        
        layout.addStretch()
        
        info_label = QLabel("Estiven Muñoz Montoya - 2025")
        info_label.setObjectName("subtitle")
        layout.addWidget(info_label)
        
        header.setLayout(layout)
        return header
    
    def create_screen_principal(self):
        """Crea la pantalla principal con 2 botones"""
        screen = QWidget()
        screen.setObjectName("leftPanel")
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(30)
        layout.setContentsMargins(50, 50, 50, 50)
        
        # Título de bienvenida
        title = QLabel("Bienvenido al Sistema")
        title.setObjectName("welcomeTitle")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Subtítulo
        subtitle = QLabel("Selecciona una opción para continuar")
        subtitle.setObjectName("welcomeSubtitle")
        subtitle.setAlignment(Qt.AlignCenter)
        layout.addWidget(subtitle)
        
        layout.addSpacing(30)
        
        # Contenedor para los botones
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(40)
        buttons_layout.setAlignment(Qt.AlignCenter)
        
        # Botón 1
        btn_opcion1 = QPushButton("📝Registrar \n\n✅Paciente\n✅Hospital")
        btn_opcion1.setObjectName("mainMenuBtn")
        btn_opcion1.setMinimumSize(250, 200)
        btn_opcion1.clicked.connect(lambda: self.cambiar_pantalla(1))
        buttons_layout.addWidget(btn_opcion1)
        
        # Botón 2
        btn_opcion2 = QPushButton("🔍Buscar \n\n✅Paciente\n✅Hospital")
        btn_opcion2.setObjectName("mainMenuBtn")
        btn_opcion2.setMinimumSize(250, 200)
        btn_opcion2.clicked.connect(lambda: self.cambiar_pantalla(2))
        buttons_layout.addWidget(btn_opcion2)
        
        layout.addLayout(buttons_layout)
        layout.addStretch()
        
        screen.setLayout(layout)
        return screen
    
    def create_screen_opcion1(self):
        """Crea la pantalla de Opción 1 con mejor distribución"""
        screen = QWidget()
        screen.setObjectName("leftPanel")
        
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header de la pantalla
        header_layout = QHBoxLayout()

        title = QLabel("📝Registrar")
        title.setObjectName("panelTitle")
        header_layout.addWidget(title)

        header_layout.addStretch()

        # Botón Volver en el header
        btn_volver = QPushButton("⬅️ Volver")
        btn_volver.setObjectName("volverBtn")
        btn_volver.setMinimumWidth(120)
        btn_volver.clicked.connect(lambda: self.cambiar_pantalla(0))
        header_layout.addWidget(btn_volver)

        layout.addLayout(header_layout)

        # Separador
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setFrameShadow(QFrame.Sunken)
        layout.addWidget(separator)

        # CONTENEDOR PRINCIPAL
        content_widget = QWidget()
        content_widget.setObjectName("contentPanel")

        content_layout = QHBoxLayout()
        content_layout.setSpacing(40)
        content_layout.setAlignment(Qt.AlignTop)

        # COLUMNA IZQUIERDA - DOCTORES
        left_col = QVBoxLayout()
        left_col.setSpacing(18)

        lbl_title_left = QLabel("Registro de Doctor")
        lbl_title_left.setStyleSheet("font-size: 18px; font-weight: bold;")
        left_col.addWidget(lbl_title_left)

        self.input_nombre = QLineEdit()
        self.input_nombre.setPlaceholderText("Nombre del doctor")
        self.input_nombre.setMinimumHeight(40)
        left_col.addWidget(self.input_nombre)

        self.input_especialidad = QLineEdit()
        self.input_especialidad.setPlaceholderText("Especialidad")
        self.input_especialidad.setMinimumHeight(40)
        left_col.addWidget(self.input_especialidad)

        self.input_dni = QLineEdit()
        self.input_dni.setPlaceholderText("DNI")
        self.input_dni.setMinimumHeight(40)
        left_col.addWidget(self.input_dni)

        self.input_hospital_doctor = QLineEdit()
        self.input_hospital_doctor.setPlaceholderText("Hospital (nombre)")
        self.input_hospital_doctor.setMinimumHeight(40)
        left_col.addWidget(self.input_hospital_doctor)

        btn_guardar_doc = QPushButton("Guardar Doctor")
        btn_guardar_doc.setMinimumHeight(45)
        btn_guardar_doc.setMinimumWidth(200)
        btn_guardar_doc.clicked.connect(self.guardar_doctor)
        left_col.addWidget(btn_guardar_doc)

        # Label de estado para doctor
        self.lbl_status_doctor = QLabel("")
        self.lbl_status_doctor.setStyleSheet("color: green; font-weight: bold;")
        self.lbl_status_doctor.setAlignment(Qt.AlignCenter)
        left_col.addWidget(self.lbl_status_doctor)

        left_col.addStretch()

        # COLUMNA DERECHA - HOSPITALES
        right_col = QVBoxLayout()
        right_col.setSpacing(18)

        lbl_title_right = QLabel("Datos del Hospital")
        lbl_title_right.setStyleSheet("font-size: 18px; font-weight: bold;")
        right_col.addWidget(lbl_title_right)

        self.input_hospital = QLineEdit()
        self.input_hospital.setPlaceholderText("Nombre del Hospital")
        self.input_hospital.setMinimumHeight(40)
        right_col.addWidget(self.input_hospital)

        btn_guardar_hosp = QPushButton("Guardar Hospital")
        btn_guardar_hosp.setMinimumHeight(45)
        btn_guardar_hosp.setMinimumWidth(200)
        btn_guardar_hosp.clicked.connect(self.guardar_hospital)
        right_col.addWidget(btn_guardar_hosp)

        # Label de estado para hospital
        self.lbl_status_hospital = QLabel("")
        self.lbl_status_hospital.setStyleSheet("color: green; font-weight: bold;")
        self.lbl_status_hospital.setAlignment(Qt.AlignCenter)
        right_col.addWidget(self.lbl_status_hospital)

        # Separador
        right_col.addSpacing(20)
        sep_hosp = QFrame()
        sep_hosp.setFrameShape(QFrame.HLine)
        sep_hosp.setFrameShadow(QFrame.Sunken)
        right_col.addWidget(sep_hosp)

        # Lista de hospitales registrados
        lbl_lista = QLabel("Hospitales Registrados")
        lbl_lista.setStyleSheet("font-size: 14px; font-weight: bold; margin-top: 10px;")
        right_col.addWidget(lbl_lista)

        self.list_hospitales = QListWidget()
        self.list_hospitales.setMinimumHeight(150)
        right_col.addWidget(self.list_hospitales)

        right_col.addStretch()

        # Agregar columnas al layout principal
        content_layout.addLayout(left_col)
        content_layout.addLayout(right_col)

        # Hacer que ambas columnas ocupen el mismo espacio
        content_layout.setStretch(0, 1)
        content_layout.setStretch(1, 1)

        content_widget.setLayout(content_layout)
        layout.addWidget(content_widget, 1)

        screen.setLayout(layout)
        return screen

    def guardar_doctor(self):
        """Guarda un doctor usando el controlador"""
        nombre = self.input_nombre.text().strip()
        dni = self.input_dni.text().strip()
        especialidad = self.input_especialidad.text().strip()
        hospital = self.input_hospital_doctor.text().strip()

        if not nombre or not dni or not especialidad or not hospital:
            QMessageBox.warning(self, "Error", "Todos los campos son obligatorios")
            return

        try:
            self.controller.crear_doctor(nombre, dni, especialidad, hospital)
            self.lbl_status_doctor.setText(f"✓ Doctor {nombre} registrado exitosamente")
            
            # Limpiar campos
            self.input_nombre.clear()
            self.input_dni.clear()
            self.input_especialidad.clear()
            self.input_hospital_doctor.clear()
            
            # Actualizar lista de hospitales
            self.actualizar_lista_hospitales()
            
            # Limpiar mensaje después de 3 segundos
            QTimer.singleShot(3000, lambda: self.lbl_status_doctor.setText(""))
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al guardar: {str(e)}")

    def guardar_hospital(self):
        """Guarda un hospital usando el controlador"""
        nombre = self.input_hospital.text().strip()

        if not nombre:
            QMessageBox.warning(self, "Error", "El nombre del hospital es obligatorio")
            return

        try:
            hospital = self.controller.crear_hospital(nombre)
            self.lbl_status_hospital.setText(f"✓ Hospital {nombre} registrado")
            
            # Limpiar campo
            self.input_hospital.clear()
            
            # Actualizar lista de hospitales
            self.actualizar_lista_hospitales()
            
            # Limpiar mensaje después de 3 segundos
            QTimer.singleShot(3000, lambda: self.lbl_status_hospital.setText(""))
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al guardar: {str(e)}")

    def actualizar_lista_hospitales(self):
        """Actualiza la lista de hospitales registrados"""
        self.list_hospitales.clear()
        for hospital in self.controller.hospitales:
            item_text = f"{hospital.nombre} ({len(hospital.doctores)} doctores)"
            self.list_hospitales.addItem(item_text)
    
    def create_screen_opcion2(self):
        """Crea la pantalla de Opción 2 (Buscar) con tabla y filtros"""
        screen = QWidget()
        screen.setObjectName("leftPanel")
        
        layout = QVBoxLayout()
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header de la pantalla
        header_layout = QHBoxLayout()
        
        title = QLabel("🔍Buscar")
        title.setObjectName("panelTitle")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Botón Volver en el header
        btn_volver = QPushButton("⬅️ Volver")
        btn_volver.setObjectName("volverBtn")
        btn_volver.setMinimumWidth(120)
        btn_volver.clicked.connect(lambda: self.cambiar_pantalla(0))
        header_layout.addWidget(btn_volver)
        
        layout.addLayout(header_layout)
        
        # Separador
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setFrameShadow(QFrame.Sunken)
        layout.addWidget(separator)
        
        # Contenido principal
        content_widget = QWidget()
        content_widget.setObjectName("contentPanel")
        
        content_layout = QVBoxLayout()
        content_layout.setSpacing(12)
        content_layout.setAlignment(Qt.AlignTop)
        
        # BARRA DE FILTRADO
        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(10)
        
        # Combo para elegir campo
        self.combo_buscar_campo = QComboBox()
        self.combo_buscar_campo.setMinimumWidth(140)
        self.combo_buscar_campo.addItem("Todos")
        self.combo_buscar_campo.addItem("DNI")
        self.combo_buscar_campo.addItem("Hospital")
        filter_layout.addWidget(self.combo_buscar_campo)
        
        # QLineEdit para escribir el término de búsqueda
        self.input_buscar = QLineEdit()
        self.input_buscar.setPlaceholderText("Escriba lo que desea buscar...")
        self.input_buscar.setMinimumWidth(250)
        filter_layout.addWidget(self.input_buscar, 1)
        
        # Botón Filtrar
        btn_filtrar = QPushButton("Buscar")
        btn_filtrar.setMinimumHeight(36)
        btn_filtrar.setMinimumWidth(120)
        btn_filtrar.clicked.connect(self.buscar_doctores)
        filter_layout.addWidget(btn_filtrar)
        
        content_layout.addLayout(filter_layout)
        
        # TABLA DE RESULTADOS
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Nombre Doctor", "DNI", "Especialidad", "Hospital"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setMinimumHeight(400)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        
        content_layout.addWidget(self.table, 1)
        
        # Conectar ENTER en el input de búsqueda
        self.input_buscar.returnPressed.connect(self.buscar_doctores)
        
        content_widget.setLayout(content_layout)
        layout.addWidget(content_widget, 1)
        
        screen.setLayout(layout)
        return screen

    def buscar_doctores(self):
        """Busca doctores según el filtro seleccionado"""
        campo = self.combo_buscar_campo.currentText()
        texto = self.input_buscar.text().strip()
        
        # Obtener resultados del controlador
        if campo == "Todos" or texto == "":
            resultados = self.controller.obtener_todos()
        elif campo == "DNI":
            resultados = self.controller.search_by_dni(texto)
        elif campo == "Hospital":
            resultados = self.buscar_por_hospital(texto)
        else:
            resultados = []
        
        # Llenar tabla con resultados
        self.llenar_tabla(resultados)
    
    def buscar_por_hospital(self, nombre_hospital):
        """Busca doctores por hospital"""
        resultados = []
        hospital = self.controller.obtener_hospital(nombre_hospital)
        
        if hospital:
            for doctor in hospital.doctores:
                resultados.append(doctor.to_row())
        
        return resultados
    
    def llenar_tabla(self, datos):
        """Llena la tabla con los datos proporcionados"""
        self.table.setRowCount(0)
        
        for fila_data in datos:
            row_position = self.table.rowCount()
            self.table.insertRow(row_position)
            
            for col, value in enumerate(fila_data):
                item = QTableWidgetItem(str(value))
                self.table.setItem(row_position, col, item)
        
        if len(datos) == 0:
            QMessageBox.information(self, "Búsqueda", "No se encontraron resultados")

    def cambiar_pantalla(self, index):
        """Cambia a la pantalla indicada por el índice"""
        # Si vamos a la pantalla de búsqueda, cargar todos los datos
        if index == 2:
            self.buscar_doctores()
        # Si vamos a la pantalla de registro, actualizar lista de hospitales
        elif index == 1:
            self.actualizar_lista_hospitales()
            
        self.stack.setCurrentIndex(index)
        
    def aplicar_estilo(self):
        """Aplica estilos CSS a la interfaz para mejorar su apariencia"""
        estilo = """
        QMainWindow {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #f0f2f5, stop:1 #e8eaf0);
        }
        
        #header {
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #667eea, stop:1 #764ba2);
            border-radius: 8px;
            padding: 8px;
            margin: 3px;
        }
        
        #title {
            color: white;
            font-size: 18px;
            font-weight: bold;
        }
        
        #subtitle {
            color: #f0f2f5;
            font-size: 11px;
            font-style: italic;
        }
        
        #leftPanel {
            background: white;
            border-radius: 6px;
            padding: 5px;
            margin: 3px;
            border: 1px solid #ddd;
        }
        
        #contentPanel {
            background: #f8f9fa;
            border-radius: 4px;
            padding: 10px;
        }
        
        #panelTitle {
            color: #2c3e50;
            font-size: 16px;
            font-weight: bold;
            margin-bottom: 5px;
        }
        
        #welcomeTitle {
            color: #2c3e50;
            font-size: 32px;
            font-weight: bold;
        }
        
        #welcomeSubtitle {
            color: #7f8c8d;
            font-size: 16px;
        }
        
        #mainMenuBtn {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #667eea, stop:1 #764ba2);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 20px;
            font-weight: bold;
            font-size: 16px;
        }
        
        #mainMenuBtn:hover {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #7e8ef0, stop:1 #8d5caf);
        }
        
        #mainMenuBtn:pressed {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #5568d3, stop:1 #5f3d85);
        }
        
        QPushButton {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #3498db, stop:1 #2980b9);
            color: white;
            border: none;
            border-radius: 4px;
            padding: 8px 15px;
            font-weight: bold;
            min-width: 80px;
            font-size: 11px;
        }
        
        QPushButton:hover {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #5dade2, stop:1 #3498db);
        }
        
        QPushButton:pressed {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #2980b9, stop:1 #1f618d);
        }
        
        #volverBtn {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #95a5a6, stop:1 #7f8c8d);
        }
        
        #volverBtn:hover {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #a8b5b6, stop:1 #95a5a6);
        }
        
        #volverBtn:pressed {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #7f8c8d, stop:1 #6c7a7b);
        }
        
        QLineEdit {
            padding: 8px;
            border: 2px solid #e0e0e0;
            border-radius: 4px;
            font-size: 12px;
        }
        
        QLineEdit:focus {
            border: 2px solid #3498db;
        }
        
        QComboBox {
            padding: 6px;
            border: 2px solid #e0e0e0;
            border-radius: 4px;
            font-size: 12px;
        }
        
        QListWidget {
            border: 2px solid #e0e0e0;
            border-radius: 4px;
            padding: 5px;
        }
        
        QTableWidget {
            gridline-color: #bdc3c7;
            selection-background-color: #3498db;
            alternate-background-color: #f8f9fa;
            font-size: 10px;
            border: 1px solid #ddd;
            border-radius: 4px;
        }
        
        QHeaderView::section {
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #34495e, stop:1 #2c3e50);
            color: white;
            padding: 5px;
            border: none;
            font-weight: bold;
            font-size: 10px;
        }
        
        QFrame[frameShape="4"] {
            color: #bdc3c7;
            max-height: 1px;
        }
        """
        self.setStyleSheet(estilo)


if __name__ == '__main__':
    # Inicializar y ejecutar la aplicación
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    # Configuración de la aplicación
    app.setApplicationName("Sistema de Información Hospitalaria")
    app.setApplicationVersion("2.0")
    app.setOrganizationName("Hospital System")
    
    # Crear y mostrar ventana principal
    window = MainWindow()
    window.show()
    
    # Ejecutar loop principal
    sys.exit(app.exec_())