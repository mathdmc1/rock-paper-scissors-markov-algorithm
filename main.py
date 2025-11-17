import random
import customtkinter

app = customtkinter.CTk()
app.geometry("500x500")
app.title("rock paper scissors with AI")
customtkinter.set_appearance_mode("Dark")

app.grid_columnconfigure((0,1,2), weight=1)
#__________________________titulo__________________________
label = customtkinter.CTkLabel(app, text="Rock Paper Scissors",text_color="#FFFFFF", font=("Arial", 24))
label.grid(row=0, column=0, columnspan=3, pady=0)
label = customtkinter.CTkLabel(app, text="With Artificial Intelligence",text_color="#FFFFFF", font=("Arial", 15))
label.grid(row=1, column=0, columnspan=3, pady=0)
label = customtkinter.CTkLabel(app, text="Score",text_color="#FFFFFF", font=("Arial", 25))
label.grid(row=2, column=0, columnspan=3, pady=20)


human_score = customtkinter.CTkLabel(app, text="0",font=("Arial", 28), text_color="#4A6CF7")
human_score.grid(row=3, column=0, pady=10)

human=customtkinter.CTkLabel(app, text="You", font=("Arial", 20), text_color="#FFFFFF")
human.grid(row=4, column=0, pady=5)

human_played_label = customtkinter.CTkLabel(app, text="", font=("Arial", 15), text_color="#FFFFFF")
human_played_label.grid(row=5, column=0, pady=5)

line = customtkinter.CTkFrame(app, width=2, height=100, fg_color="#FFFFFF")
line.grid(row=3, column=1, padx=20, rowspan=2)


winer_looser_label = customtkinter.CTkLabel(app, text="Start Game", font=("Arial", 30), text_color="#FFFFFF")
winer_looser_label.grid(row=6, column=0, columnspan=3, pady=20)


ia_score = customtkinter.CTkLabel(app, text="0",font=("Arial", 28), text_color="#4A6CF7")
ia_score.grid(row=3, column=2, pady=10)

ia=customtkinter.CTkLabel(app, text="AI", font=("Arial", 20), text_color="#FFFFFF")
ia.grid(row=4, column=2, pady=5)

ia_played_label = customtkinter.CTkLabel(app, text="", font=("Arial", 15), text_color="#FFFFFF")
ia_played_label.grid(row=5, column=2, pady=5)


rock_button = customtkinter.CTkButton(app, text="Rock", width=100, height=50,command=lambda:main("piedra"))
rock_button.grid(row=7, column=0, pady=10)
paper_button = customtkinter.CTkButton(app, text="Paper", width=100, height=50,command=lambda:main("papel"))
paper_button.grid(row=7, column=1, pady=10)
scissors_button = customtkinter.CTkButton(app, text="Scissors", width=100, height=50,command=lambda:main("tijera"))
scissors_button.grid(row=7, column=2, pady=10)




ia_score_counter=0
human_score_counter=0
elementos=["piedra","papel","tijera"]
jugadas={"piedra":{"piedra":0,"papel":0,"tijera":0},
         "papel":{"piedra":0,"papel":0,"tijera":0},
         "tijera":{"piedra":0,"papel":0,"tijera":0},
}
ultimo_juego=None
def main(jugada_actual):
    global ultimo_juego
    computadora=predecir(ultimo_juego)
    ultimo_juego=registrar(jugada_actual,ultimo_juego)
    definir_ganador(jugada_actual,computadora)



def definir_ganador(jugada_actual,computadora):
    global ia_score_counter
    global human_score_counter
    global ia_score
    global human_score
    global winer_looser_label
    global ia_played_label
    global human_played_label
    ia_played_label.configure(text=computadora)
    human_played_label.configure(text=jugada_actual)
    if computadora == jugada_actual:
        winer_looser_label.configure(text="empate",text_color="#4A6CF7")
    elif counter(jugada_actual)==computadora:
        winer_looser_label.configure(text="perdiste",text_color="#FF5733")
        ia_score_counter+=1
        ia_score.configure(text=str(ia_score_counter))
    else:
        winer_looser_label.configure(text="ganaste",text_color="#28A745")
        human_score_counter+=1
        human_score.configure(text=str(human_score_counter))

def registrar(jugada_actual,ultimo_juego):
    if ultimo_juego!= None:
        jugadas[ultimo_juego][jugada_actual] += 1
    ultimo_juego=jugada_actual
    return ultimo_juego


def predecir(ultimo_juego):
    print(jugadas)
    if ultimo_juego == None: 
        return random.choice(elementos)
    if all(v == 0 for v in jugadas[ultimo_juego].values()):
        return random.choice(elementos)
    siguiente_jugada=max(jugadas[ultimo_juego],key=jugadas[ultimo_juego].get)
    return counter(siguiente_jugada)


def counter(jugada):
    if jugada == "piedra": return "papel"
    if jugada == "papel": return "tijera"
    if jugada == "tijera": return "piedra"
    
if __name__ == "__main__":
    app.mainloop()