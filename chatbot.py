import tkinter as tk
import spacy

# Cargar modelo en español
nlp = spacy.load("es_core_news_sm")

# Diccionario simple
respuestas = {
    "saludar": ["Hola, ¿cómo estás?", "¡Hey! Qué gusto verte.", "Buenas, ¿todo bien?"],
    "clima": ["Creo que hará buen clima.", "Parece que lloverá.", "Hace calor, ¿no?"],
    "emocion": ["Me alegra escuchar eso.", "Ánimo, todo mejorará.", "Entiendo cómo te sientes."],
    "despedida": ["Adiós, cuídate.", "Hasta pronto.", "Nos vemos pronto."]
}

# PLN 
def tokenizar_texto(texto):
    doc = nlp(texto.lower())
    return [token.text for token in doc]

def lematizar_texto(texto):
    doc = nlp(texto.lower())
    return [token.lemma_ for token in doc]

def etiquetar(texto):
    doc = nlp(texto.lower())
    return [(token.text, token.pos_) for token in doc]

# RESPUESTAS
def generar_respuesta(texto):
    tokens = tokenizar_texto(texto)
    lemas = lematizar_texto(texto)
    pos_tags = etiquetar(texto)

    #detectar saludo por token o lema
    if any(pal in lemas for pal in ["hola", "buenos", "saludar"]) or "hola" in tokens:
        return respuestas["saludar"][0]

    # detectar clima usando lema o directamente "clima" como token
    elif "clima" in lemas or "tiempo" in lemas:
        return respuestas["clima"][0]

    # usar etiquetado si hay un adjetivo que denote emoción
    elif any(pal in lemas for pal in ["triste", "feliz", "cansado"]) or "ADJ" in pos_tags:
        return respuestas["emocion"][0]

    # despedida usando token o lema
    elif any(pal in lemas for pal in ["adios", "chao", "hasta"]) or "adios" in tokens:
        return respuestas["despedida"][0]

    else:
        return "No estoy seguro de qué decir, pero suena interesante."
    
# INTERFAZ
def enviar():
    entrada = entrada_usuario.get()
    if entrada.strip() != "":
        historial_texto.insert(tk.END, f"Tú: {entrada}\n", "user")
        respuesta = generar_respuesta(entrada)
        historial_texto.insert(tk.END, f"Bot: {respuesta}\n", "bot")
        historial_texto.insert(tk.END, "-"*50 + "\n", "separador")
        entrada_usuario.set("")

# Crear ventana
ventana = tk.Tk()
ventana.title("Chatbot Simple en Español")

# Área de historial
historial_texto = tk.Text(ventana, wrap="word", height=38, width=80, bg="#1e1e1e", fg="white")
historial_texto.pack(padx=10, pady=10)

# Estilo de mensajes
historial_texto.tag_config("user", foreground="cyan")
historial_texto.tag_config("bot", foreground="lightgreen")
historial_texto.tag_config("analisis", foreground="yellow")
historial_texto.tag_config("separador", foreground="gray")

# Entrada de usuario
entrada_usuario = tk.StringVar()
entrada_caja = tk.Entry(ventana, textvariable=entrada_usuario, width=60)
entrada_caja.pack(side=tk.LEFT, padx=10, pady=10)

# Botón enviar
boton_enviar = tk.Button(ventana, text="Enviar", command=enviar)
boton_enviar.pack(side=tk.LEFT)

ventana.mainloop()
