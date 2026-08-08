import os
from PyQt5.QtWidgets import (QApplication,
QWidget,
QLabel, 
QPushButton, 
QListWidget,
QHBoxLayout,
QVBoxLayout,
QFileDialog)

from PyQt5.QtCore import Qt 
from PIL import Image
from PIL.ImageFilter import SHARPEN
from PyQt5.QtGui import QPixmap


#Creando la app
app = QApplication([])
#Ventana
ventana = QWidget()
ventana.resize(700, 500)
ventana.setWindowTitle("Editor simple")

#Creando los componentes

boton_carpeta = QPushButton("Carpeta")
lista_archivos = QListWidget()
etiqueta_imagen = QLabel("Imagen")
boton_izquierda = QPushButton("Izquierda")
boton_derecha = QPushButton("Derecha")
boton_reflejo = QPushButton("Reflejo")
boton_nitidez = QPushButton("Nitidez")
boton_blanco_negro = QPushButton("Blanco y Negro")

linea_principal = QHBoxLayout()

columna_1 = QVBoxLayout()
columna_2 = QVBoxLayout()

#Columna 1
columna_1.addWidget(boton_carpeta)
columna_1.addWidget(lista_archivos)

#Columna 2
columna_2.addWidget(etiqueta_imagen)

#Fila de botones
fila_botones = QHBoxLayout()
fila_botones.addWidget(boton_izquierda)
fila_botones.addWidget(boton_derecha)
fila_botones.addWidget(boton_nitidez)
fila_botones.addWidget(boton_reflejo)
fila_botones.addWidget(boton_blanco_negro)

columna_2.addLayout(fila_botones)

linea_principal.addLayout(columna_1, 20)
linea_principal.addLayout(columna_2, 80)

ventana.setLayout(linea_principal)
ventana.show()

#Creamos la función para abrir la ventana del explorador en la computadora

carpeta_trabajo = ""
def elegir_carpeta():
    global carpeta_trabajo
    carpeta_trabajo = QFileDialog.getExistingDirectory()

def mostrar_lista_archivos():
    extensiones = [".jpg", ".jpeg", ".png", ".gif",".bmp"]
    elegir_carpeta()
    nombres = filtrar_archivos(os.listdir(carpeta_trabajo), extensiones)
    lista_archivos.clear()

    for archivo in nombres:
        lista_archivos.addItem(archivo)

def filtrar_archivos(archivos, extensiones):
    resultado = []
    for archivo in archivos:
        for extension in extensiones:
            if archivo.endswith(extension):
                resultado.append(archivo)
    return resultado

#clase procesadora de imágenes
class ProcesadorImagen():
    def __init__(self):
        self.imagen = None
        self.nombre_archivo = None
        self.carpeta_guardado = "Editadas/"

    def cargar_imagen(self, nombre_archivo):
        self.nombre_archivo = nombre_archivo
        ruta_completa = os.path.join(carpeta_trabajo, nombre_archivo)
        self.imagen = Image.open(ruta_completa)

    def mostrar_imagen(self, ruta):
        etiqueta_imagen.hide()
        imagen_pixmap = QPixmap(ruta)
        ancho = etiqueta_imagen.width()
        alto = etiqueta_imagen.height()
        imagen_pixmap = imagen_pixmap.scaled(ancho, alto, Qt.KeepAspectRatio)
        etiqueta_imagen.setPixmap(imagen_pixmap)
        etiqueta_imagen.show()

    def hacer_blanco_negro(self):
        if self.imagen is None:
            return
        self.imagen = self.imagen.convert("L")
        self.guardar_imagen()
        ruta_imagen = os.path.join(carpeta_trabajo, 
                                   self.carpeta_guardado, 
                                   self.nombre_archivo)
        
        self.mostrar_imagen(ruta_imagen)

    def girar_izquierda(self):
        if self.imagen is None:
            return
        self.imagen = self.imagen.transpose(Image.ROTATE_90)
        self.guardar_imagen()
        ruta_imagen = os.path.join(carpeta_trabajo, 
                                   self.carpeta_guardado, 
                                   self.nombre_archivo)
        
        self.mostrar_imagen(ruta_imagen)

    def girar_derecha(self):
        if self.imagen is None:
            return
        self.imagen = self.imagen.transpose(Image.ROTATE_270)
        self.guardar_imagen()
        ruta_imagen = os.path.join(carpeta_trabajo, 
                                   self.carpeta_guardado, 
                                   self.nombre_archivo)
        
        self.mostrar_imagen(ruta_imagen)

    def reflejar(self):
        if self.imagen is None:
            return
        self.imagen = self.imagen.transpose(Image.FLIP_LEFT_RIGHT)
        self.guardar_imagen()
        ruta_imagen = os.path.join(carpeta_trabajo, 
                                   self.carpeta_guardado, 
                                   self.nombre_archivo)
        
        self.mostrar_imagen(ruta_imagen)

    def nitidez(self):
        if self.imagen is None:
            return
        self.imagen = self.imagen.filter(SHARPEN)
        self.guardar_imagen()
        ruta_imagen = os.path.join(carpeta_trabajo, 
                                   self.carpeta_guardado, 
                                   self.nombre_archivo)
        
        self.mostrar_imagen(ruta_imagen)


    def guardar_imagen(self):
        """
        Guarda una copia de la imagen modificada en una subcarpeta.
        """
        ruta_carpeta = os.path.join(carpeta_trabajo, self.carpeta_guardado)
 
        if not os.path.exists(ruta_carpeta):
            os.mkdir(ruta_carpeta)
 
        ruta_completa = os.path.join(ruta_carpeta, self.nombre_archivo)
 
        self.imagen.save(ruta_completa)
#Objeto imagen
imagen_trabajo = ProcesadorImagen()

def mostrar_imagen_elegida():
    if lista_archivos.currentRow() >= 0:
        nombre_archivo = lista_archivos.currentItem().text()
        imagen_trabajo.cargar_imagen(nombre_archivo)
        ruta_imagen = os.path.join(carpeta_trabajo,imagen_trabajo.nombre_archivo)
        imagen_trabajo.mostrar_imagen(ruta_imagen)

#Eventos
boton_carpeta.clicked.connect(mostrar_lista_archivos)
lista_archivos.currentRowChanged.connect(mostrar_imagen_elegida)
boton_blanco_negro.clicked.connect(imagen_trabajo.hacer_blanco_negro)
boton_izquierda.clicked.connect(imagen_trabajo.girar_izquierda)
boton_derecha.clicked.connect(imagen_trabajo.girar_derecha)
boton_reflejo.clicked.connect(imagen_trabajo.reflejar)
boton_nitidez.clicked.connect(imagen_trabajo.nitidez)

app.exec_()