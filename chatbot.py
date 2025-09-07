import tkinter as tk
import spacy

# Cargar modelo en español
nlp = spacy.load("es_core_news_sm")

# Diccionario de respuestas simples
respuestas = {
    "saludar": ["Hola, ¿cómo estás?", "¡Hey! Qué gusto verte.", "Buenas, ¿todo bien?"],
    "clima": ["Creo que hará buen clima.", "Parece que lloverá.", "Hace calor, ¿no?"],
    "emocion": ["Me alegra escuchar eso.", "Ánimo, todo mejorará.", "Entiendo cómo te sientes."],
    "despedida": ["Adiós, cuídate.", "Hasta pronto.", "Nos vemos pronto."]
}

# Función para analizar el texto y decidir respuesta
def generar_respuesta(texto):
    doc = nlp(texto.lower())
    lemas = [token.lemma_ for token in doc]
    pos_tags = [token.pos_ for token in doc]

    # Reglas básicas basadas en lemas
    if any(pal in lemas for pal in ["hola", "buenos", "saludar"]):
        return respuestas["saludar"][0]
    elif "clima" in lemas or "tiempo" in lemas:
        return respuestas["clima"][0]
    elif any(pal in lemas for pal in ["triste", "feliz", "cansado"]):
        return respuestas["emocion"][0]
    elif any(pal in lemas for pal in ["adiós", "chao", "hasta"]):
        return respuestas["despedida"][0]
    else:
        return "No estoy seguro de qué decir, pero suena interesante."

# Función de interacción
def enviar():
    entrada = entrada_usuario.get()
    if entrada.strip() != "":
        historial_texto.insert(tk.END, f"Tú: {entrada}\n", "user")
        respuesta = generar_respuesta(entrada)
        historial_texto.insert(tk.END, f"Bot: {respuesta}\n", "bot")
        entrada_usuario.set("")

# Crear interfaz
ventana = tk.Tk()
ventana.title("Chatbot Simple en Español")

# Área de historial
historial_texto = tk.Text(ventana, wrap="word", height=20, width=70, bg="#1e1e1e", fg="white")
historial_texto.pack(padx=10, pady=10)

# Estilo de mensajes
historial_texto.tag_config("user", foreground="cyan")
historial_texto.tag_config("bot", foreground="lightgreen")

# Entrada de usuario
entrada_usuario = tk.StringVar()
entrada_caja = tk.Entry(ventana, textvariable=entrada_usuario, width=50)
entrada_caja.pack(side=tk.LEFT, padx=10, pady=10)

# Botón enviar
boton_enviar = tk.Button(ventana, text="Enviar", command=enviar)
boton_enviar.pack(side=tk.LEFT)

ventana.mainloop()
