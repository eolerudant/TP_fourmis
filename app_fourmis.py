import flet as ft 
import random
import math
def main(page):
    page.title = "Algorithme de Colonie de Fourmis"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20

    titre = ft.Text("Visualisation de l'Algorithme", size=24)
    bouton = ft.Button("Cliquez-moi", on_click=lambda e: print("Bouton cliqué!"))
    
    page.add(ft.Column([titre, bouton]))
    
    #Champs de paramètres
    noeuds = ft.TextField(label="noeuds", value="20", width=150)
    fourmis = ft.TextField(label="fourmis", value="15", width=150)
    iter = ft.TextField(label="itérations", value="100", width=150)
    
    démarrage_texte = ft.Text("Prêt à démarrer", size=16, color="green")

    zone_graphique = ft.Container(width=600, height=500, bgcolor="white", border=ft.Border.all(2, "blue"))
    

    #Création des noeuds aléatoires
    nodes =[]

    def dessiner_graphe():
        
        shapes = []
        i=0
        for (x,y) in nodes:
            i+=1
            cercle = ft.Container(
            width=20, height=20,
            bgcolor="green",
            border_radius=10,
            left=x-10, top=y-10,
            content=ft.Text(str(i), size=10, color="white"),
            alignment=ft.Alignment(0,0)
            )
            shapes.append(cercle)
        zone_graphique.content = ft.Stack(controls=shapes, width=600, height=500)
        page.update()
    
    def calculer_distance():
        distances=[]
        i=-1
        for (x,y) in nodes:
            i+=1
            row=[]
            j=-1
            for (r,s) in nodes :
                j+=1
                row.append(math.sqrt((r-x)**2 + (s-y)**2))
            distances.append(row)
        return distances
    def generer_nodes():
        nonlocal nodes
        try:
            N = int(noeuds.value)
        except ValueError:
            N = 20
        nodes = []
        for i in range (N):
            x = random.uniform(50, 550)
            y = random.uniform(50, 450)
            nodes.append((x,y))
        distances = calculer_distance()
        dessiner_graphe()
        print(f"{len(nodes)} nœuds générés")
        print(f"Distance entre nœud 0 et 1 : {distances[0][1]:.2f}")
    btn_generer = ft.Button("Générer le Graphe",
        on_click=lambda e: generer_nodes())
    page.add(ft.Column([ft.Text("Paramètres de l'Algorithme", size=20),
    ft.Row([noeuds, fourmis, iter]),btn_generer, ft.Divider(), démarrage_texte, zone_graphique]))

    generer_nodes()
ft.run(main)

#fin de la partie 4