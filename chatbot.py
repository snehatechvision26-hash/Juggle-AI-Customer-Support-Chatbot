# ==========================================
# 1. IMPORT LIBRARIES
# ==========================================

from google import genai
from config import GEMINI_API_KEY

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import os
import numpy as np


# ==========================================
# 2. CREATE GEMINI CLIENT
# ==========================================

client = genai.Client(api_key=GEMINI_API_KEY)


# ==========================================
# 3. LOAD KNOWLEDGE BASE
# ==========================================

def load_knowledge_base():

    knowledge = ""

    folder_path = os.path.join(
        os.path.dirname(__file__),
        "knowledge_base"
    )

    for filename in sorted(os.listdir(folder_path)):

        if filename.endswith(".txt"):

            file_path = os.path.join(folder_path, filename)

            with open(file_path, "r", encoding="utf-8") as file:

                knowledge += file.read() + "\n"

    return knowledge


# ==========================================
# 4. TEXT CHUNKING
# ==========================================

def chunk_text(text, chunk_size=500, overlap=100):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        if end >= len(text):
            break

        start = end - overlap

    return chunks


# ==========================================
# 5. GENERATE LOCAL TF-IDF VECTORS
# ==========================================

def generate_embeddings(chunks):

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    embeddings = vectorizer.fit_transform(chunks)

    return vectorizer, embeddings


# ==========================================
# 6. SEARCH RELEVANT KNOWLEDGE
# ==========================================

def search_knowledge_base(
    query,
    chunks,
    vectorizer,
    embeddings,
    top_k=3
):

    query_vector = vectorizer.transform([query])

    similarities = cosine_similarity(
        query_vector,
        embeddings
    ).flatten()

    top_indices = np.argsort(similarities)[-top_k:][::-1]

    relevant_chunks = []

    for index in top_indices:

        if similarities[index] > 0:

            relevant_chunks.append(chunks[index])

    return relevant_chunks


# ==========================================
# 7. GENERATE AI RESPONSE
# ==========================================

def generate_response(query, relevant_chunks):

    if not relevant_chunks:

        return (
            "I'm sorry, I couldn't find relevant information "
            "in Juggle's knowledge base. Please contact "
            "customer support for further assistance."
        )

    context = "\n\n".join(relevant_chunks)

    prompt = f"""
    You are Juggle's AI Customer Support Assistant.

    Answer the customer's question using the
    following company knowledge-base information.

    Knowledge Base:
    {context}

    Customer Question:
    {query}

    Instructions:
    1. Give clear, polite and helpful answers.
    2. Use the provided knowledge-base information.
    3. Do not invent company policies or product details.
    4. If the answer is unavailable, politely say so.
    5. Never invent order status or payment transaction details.

    Answer:
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


# ==========================================
# 8. MAIN CHATBOT EXECUTION
# ==========================================

if __name__ == "__main__":

    print("Loading Juggle Knowledge Base...")

    knowledge = load_knowledge_base()

    chunks = chunk_text(knowledge)

    print("Total chunks:", len(chunks))

    print("\nGenerating local TF-IDF vectors...")

    vectorizer, embeddings = generate_embeddings(chunks)

    print("Knowledge base indexed successfully!")

    print("\n================================")
    print(" JUGGLE AI CUSTOMER SUPPORT BOT ")
    print("================================")

    while True:

        query = input("\nYou: ").strip()

        # ORDER SUPPORT

        if query.upper().startswith("JUG"):

            order = get_order_status(query)

            if order:

                print("\nJuggle Bot: Here are your order details:")
                print("Product:", order["product"])
                print("Order Status:", order["status"])
                print("Expected Delivery:", order["delivery"])

            else:

                print("\nJuggle Bot: Sorry, we could not find this Order ID.")

            continue

        # PAYMENT SUPPORT

        payment_response = get_payment_support(query)

        if payment_response:

            print("\nJuggle Bot:", payment_response["message"])
            print(payment_response["solution"])

            continue

        # EXIT CONDITION

        if query.lower() in ["exit", "quit", "bye"]:

            print("Juggle Bot: Thank you for contacting Juggle!")
            break

        # EMPTY INPUT

        if not query:

            print("Juggle Bot: Please enter your question.")
            continue

        # KNOWLEDGE BASE SEARCH

        relevant_chunks = search_knowledge_base(
            query,
            chunks,
            vectorizer,
            embeddings
        )

        # GENERATE AI RESPONSE

        answer = generate_response(
            query,
            relevant_chunks
        )

        print("\nJuggle Bot:", answer)
