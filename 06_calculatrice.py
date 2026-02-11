from PySide6.QtWidgets import QMainWindow, QApplication, QWidget, QLabel, QSpinBox, QLineEdit, QHBoxLayout, QComboBox

class MainWindow(QMainWindow):
    def __init__ (self):
        super(MainWindow, self).__init__()

        # Widget basique qui sert de base à la hiérarchie # des sous-widgets.
        widget = QWidget()

        # Précise que le widget principal de la fenêtre est # le widget qui vient d'être d'instancié.
        self.setCentralWidget(widget)

        # Nouvelle disposition horizontale.
        layout = QHBoxLayout()
        # Attribution de la disposition horizontale # au widget principal.
        widget.setLayout(layout)

        # Les opérandes sont représentés par des spinboxes.
        self.operande1 = QSpinBox()
        self.operande2 = QSpinBox()

        # Un menu déroulant permet de choisir l'opération # à appliquer. D'abord il faut l'instancier.
        self.operation = QComboBox()
        # Ensuite, on insère les symboles dans le menu pour # pouvoir les sélectionner par la suite.
        [self.operation.addItem(op) for op in ["+", "-", "*", "/"]]

        # Enfin, le résultat de l'opération est représenté par # une zone de texte.
        self.resultat = QLineEdit()

        # Utilisation d'un générateur afin d'ajouter facilement # les widgets au layout.
        widgets = [self.operande1, self.operation, self.operande2, QLabel("="), self.resultat]
        [layout.addWidget(widget) for widget in widgets]

        # La classe QSpinBox émet un signal valueChanged(int)
        # lorsque la valeur affichée dans la spinbox est modifiée.
        # On connecte ce signal au port calculer(), qui est une
        # méthode de la classe MainWindow. Les prototypes sont
        # différents, mais le fait de perdre le paramètre du
        # signal est sans importance car le port peut récupérer
        # la nouvelle valeur en accédant directement à la spinbox.
        self.operande1.valueChanged.connect(self.calculer)
        self.operande2.valueChanged.connect(self.calculer)

        # La classe QComboBox émet un signal
        # currentTextChanged(QString) lorsque l'utilisateur a
        # sélectionné une nouvelle valeur dans le menu déroulant.
        # On connecte ce signal au port calculer(). Ici aussi,
        # le nouveau texte du menu déroulant porté par le signal # peut être ignoré.
        self.operation.currentIndexChanged.connect(self.calculer)

        # Afin que le widget affichant le résultat soit à jour dès
        # la construction de la fenêtre, on effectue le calcul
        # dès le constructeur.
        self.calculer()

    def calculer(self):
        # Premier opérande.
        a = self.operande1.value()
        # Deuxième opérande.
        b = self.operande2.value()

        # On effectue l'opération correspondant au texte sélectionné dans le menu
        # déroulant et on transforme le résultat en chaîne de caractères grâce à la
        # fonction str().
        match (self.operation.currentText()):
            case "+":
                resultat = str(a + b)
            case "-":
                resultat = str(a - b)
            case "*":
                resultat = str(a * b)
            case "/":
                # Attention à la division par zéro !
                try:
                    resultat = str(a / b)
                except ZeroDivisionError as e:
                    resultat = "Division par zéro"

        # On change le champ texte avec le résultat de l'opération.
        self.resultat.setText(resultat)


if __name__ == '__main__':
    # Requis pour obtenir sys.argv.
    import sys

    # QApplication requiert la liste des arguments passée # à l'exécutable lors de son instanciation.
    app = QApplication(sys.argv)

    # Création de la fenêtre principale.
    window = MainWindow()

    # Affichage de la fenêtre principale.
    window.show()

    # Démarrage de la boucle événementielle, dont la valeur # de retour servira de code de sortie de l'exécution.
    sys.exit(app.exec())
