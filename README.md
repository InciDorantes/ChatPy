# ChatPy — Chatbot con NLP e Intents

ChatPy es un chatbot en español desarrollado con Python, entrenado con 
una red neuronal feedforward y procesamiento de lenguaje natural (NLP) 
usando NLTK. Responde preguntas basándose en intenciones predefinidas 
(intents) con un umbral de confianza para evitar respuestas incorrectas.

---

## ¿Cómo funciona?

1. El usuario escribe un mensaje
2. Se tokeniza y transforma en un vector Bag of Words
3. Una red neuronal (PyTorch) predice la intención del mensaje
4. Si la probabilidad supera el 75%, responde con una frase aleatoria 
   del intent correspondiente
5. Si no, pide al usuario que reformule su pregunta

---

## Tecnologías

- Python 
- PyTorch — red neuronal feedforward
- NLTK — tokenización y procesamiento de texto
- JSON — definición de intents y respuestas

---

## Estructura del proyecto

ChatPy/<br>
├── intents.json       # Intenciones, patrones y respuestas del chatbot<br>
├── model.py           # Arquitectura de la red neuronal (NeuralNet)<br>
├── nltk_utils.py      # Tokenización y Bag of Words<br>
├── train.py           # Entrenamiento del modelo<br>
├── chat.py            # Archivo principal — ejecuta el chatbot<br>
└── data.pth           # Modelo entrenado (pesos guardados)<br>

---

## Instalación y uso

### 1. Clona el repositorio
git clone https://github.com/InciDorantes/ChatPy.git
cd ChatPy

### 2. Instala las dependencias
pip install torch nltk

### 3. (Opcional) Re-entrena el modelo
python train.py

### 4. Ejecuta el chatbot
python chat.py

### 5. Para salir, escribe:
quite

---

## Personalización

Puedes agregar nuevas intenciones editando el archivo `intents.json`:

{
  "intents": [
    {
      "tag": "saludo",
      "patterns": ["Hola", "Buenas", "Hey"],
      "responses": ["¡Hola! ¿En qué puedo ayudarte?", "¡Buenas!"]
    }
  ]
}

---

## Características

- Respuestas en español
- Umbral de confianza del 75% para evitar respuestas incorrectas
- Compatible con GPU (CUDA) y CPU
- Fácilmente extensible con nuevos intents

---

## Autora

Inci Dorantes Malpica
[LinkedIn](https://www.linkedin.com/in/inci-dorantes-malpica-366b131b9/) 
| [GitHub](https://github.com/InciDorantes)
