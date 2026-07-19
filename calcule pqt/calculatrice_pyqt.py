import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QGridLayout, QLineEdit, QPushButton,
    QSizePolicy
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class Calculatrice(QWidget):

    def __init__(self):
        super().__init__()

        self.expression = ""

        self.setWindowTitle("Calculatrice")
        self.setFixedSize(360, 560)
        self.setStyleSheet("background-color:#111827;")

        self.creer_interface()

    def creer_interface(self):

        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(15)

        self.ecran = QLineEdit("0")
        self.ecran.setReadOnly(True)
        self.ecran.setAlignment(Qt.AlignRight)
        self.ecran.setFont(QFont("Arial", 24, QFont.Bold))
        self.ecran.setFixedHeight(80)

        self.ecran.setStyleSheet("""
        QLineEdit{
            background:#1F2937;
            color:white;
            border:2px solid #374151;
            border-radius:12px;
            padding-right:15px;
        }
        """)

        layout.addWidget(self.ecran)

        grille = QGridLayout()
        grille.setHorizontalSpacing(10)
        grille.setVerticalSpacing(10)

        boutons = [

            ("C",0,0,"#EF4444"),
            ("←",0,1,"#EF4444"),
            ("(",0,2,"#3B82F6"),
            (")",0,3,"#3B82F6"),

            ("%",1,0,"#8B5CF6"),
            ("/",1,1,"#F59E0B"),
            ("*",1,2,"#F59E0B"),
            ("-",1,3,"#F59E0B"),

            ("7",2,0,"#374151"),
            ("8",2,1,"#374151"),
            ("9",2,2,"#374151"),
            ("+",2,3,"#F59E0B"),

            ("4",3,0,"#374151"),
            ("5",3,1,"#374151"),
            ("6",3,2,"#374151"),
            ("=",3,3,"#22C55E"),

            ("1",4,0,"#374151"),
            ("2",4,1,"#374151"),
            ("3",4,2,"#374151"),

            ("0",5,0,"#374151"),
            (".",5,3,"#374151"),
        ]

        for texte, ligne, colonne, couleur in boutons:

            bouton = QPushButton(texte)
            bouton.setFont(QFont("Arial",16,QFont.Bold))
            bouton.setMinimumSize(70,60)

            bouton.setSizePolicy(
                QSizePolicy.Expanding,
                QSizePolicy.Expanding
            )

            bouton.setStyleSheet(f"""
            QPushButton {{
                background-color:{couleur};
                color:white;
                border:none;
                border-radius:12px;
            }}

            QPushButton:hover {{
                background-color:#64748B;
            }}

            QPushButton:pressed {{
                background-color:#94A3B8;
            }}
            """)

            bouton.clicked.connect(
                lambda checked, t=texte: self.gerer_clic(t)
            )

            if texte == "=":
                # Le bouton = occupe 2 lignes
                grille.addWidget(bouton, ligne, colonne, 2, 1)

            elif texte == "0":
                # Le bouton 0 occupe 3 colonnes
                grille.addWidget(bouton, ligne, colonne, 1, 3)

            else:
                grille.addWidget(bouton, ligne, colonne)

        layout.addLayout(grille)
        self.setLayout(layout)

    def gerer_clic(self, valeur):

        if valeur == "C":
            self.expression = ""

        elif valeur == "←":
            self.expression = self.expression[:-1]

        elif valeur == "=":
            self.calculer()
            return

        elif valeur == "%":
            self.expression += "/100"

        else:
            self.expression += valeur

        self.ecran.setText(self.expression if self.expression else "0")

    def calculer(self):

        try:
            resultat = eval(self.expression, {"__builtins__": None}, {})
            self.expression = str(resultat)
            self.ecran.setText(self.expression)

        except Exception:
            self.expression = ""
            self.ecran.setText("Erreur")

    def keyPressEvent(self, event):

        caractere = event.text()
        touche = event.key()

        if caractere in "0123456789.+-*/()":
            self.expression += caractere
            self.ecran.setText(self.expression)

        elif touche in (Qt.Key_Return, Qt.Key_Enter):
            self.calculer()

        elif touche == Qt.Key_Backspace:
            self.expression = self.expression[:-1]
            self.ecran.setText(self.expression if self.expression else "0")

        elif touche == Qt.Key_Escape:
            self.expression = ""
            self.ecran.setText("0")


if __name__ == "__main__":

    app = QApplication(sys.argv)

    fenetre = Calculatrice()
    fenetre.show()

    sys.exit(app.exec_())