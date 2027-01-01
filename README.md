# 🛍️ Juggle AI – Customer Support Chatbot

**Your Everything Store**

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![AI](https://img.shields.io/badge/AI-Google%20Gemini-purple)
![Status](https://img.shields.io/badge/Status-Completed-success)

Juggle AI is an AI-powered customer support chatbot developed for a fictional e-commerce platform called Juggle. It helps customers get information about products, orders, payments, shipping, returns and refunds through a conversational interface.

## 📌 Problem Statement

E-commerce customers often need quick assistance with order tracking, payment failures, product information, delivery queries and return or refund requests.

Traditional customer support systems may involve waiting for human assistance.

Juggle AI aims to simplify this process by providing an AI-powered conversational assistant that retrieves relevant information from a company knowledge base and generates helpful responses.

## 🎯 Project Objectives

- Build an AI-powered customer support chatbot.
- Provide conversational responses to customer queries.
- Retrieve relevant information from a structured knowledge base.
- Support common e-commerce customer service scenarios.
- Improve the accessibility and efficiency of customer support.

## ✨ Key Features

### 1. Customer Greeting
- Greets customers.
- Recognizes and remembers the customer's name during a session.
- Handles basic conversational interactions.

### 2. Order Support
- Retrieves sample order information using Order IDs.
- Displays product name, order status and expected delivery date.
- Handles invalid Order IDs.

### 3. Payment Support
- Provides information about accepted payment methods.
- Handles failed payment queries.
- Provides guidance for deducted but unconfirmed payments.
- Handles duplicate payment queries.

### 4. Return and Refund Support
- Explains return eligibility and conditions.
- Provides guidance for damaged or incorrect products.
- Explains replacement and exchange procedures.
- Provides refund processing information.

### 5. Product Information
- Displays product information.
- Searches products by category and budget.
- Provides product prices, IDs, features and availability.

### 6. AI-Powered Conversational Support
- Uses the Gemini API to generate conversational responses.
- Retrieves relevant information from the company knowledge base.
- Uses TF-IDF and Cosine Similarity for information retrieval.
- Handles unsupported questions without intentionally inventing company policies.

## 🧠 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini API | AI response generation |
| Google Gen AI SDK | Gemini API integration |
| Scikit-learn | TF-IDF vectorization and Cosine Similarity |
| NumPy | Numerical operations |
| Python-dotenv | Environment variable management |
| Git and GitHub | Version control and project hosting |

## 🔍 AI/ML Concepts Used

### 1. Retrieval-Augmented Generation (RAG)

RAG combines information retrieval with AI-generated responses.

The chatbot first retrieves relevant information from its knowledge base and then provides that context to the Gemini model to generate a response.

### 2. TF-IDF (Term Frequency–Inverse Document Frequency)

TF-IDF converts text into numerical feature vectors based on the importance of words in documents.

### 3. Cosine Similarity

Cosine Similarity measures the similarity between the customer's query vector and knowledge-base vectors.

It helps identify relevant text chunks for response generation.

### 4. Natural Language Processing (NLP)

The chatbot processes customer queries and retrieves information based on their textual content.

## 🏗️ Project Architecture

```text
                Customer
                   |
                   v
             Streamlit App
                 app.py
                   |
                   v
           Query Processing
                   |
          +--------+--------+
          |        |        |
          v        v        v
        Orders  Payments  Products
          |        |        |
          +--------+--------+
                   |
                   v
             RAG Pipeline
              chatbot.py
                   |
                   v
          Knowledge Base Search
                   |
             TF-IDF + Cosine
                Similarity
                   |
                   v
           Relevant Information
                   |
                   v
             Gemini API
                   |
                   v
           Generated Response
                   |
                   v
                Customer
```

## 📂 Project Structure

```text
juggle-ai-customer-support-chatbot/
│
├── app.py
├── chatbot.py
├── orders.py
├── payments.py
├── products.py
├── config.py
│
├── knowledge_base/
│   ├── company_info.txt
│   ├── product_catalogue.txt
│   ├── faq.txt
│   ├── shipping_policy.txt
│   ├── payment_policy.txt
│   └── return_refund_policy.txt
│
├── screenshots/
│   ├── greeting.png
│   ├── Juggle AI – Trending Products.png
│   ├── payment_support.png
│   ├── return_refund.png
│   └── product_information.png
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 📚 Knowledge Base

The chatbot uses six knowledge-base documents:

| File | Description |
|---|---|
| `company_info.txt` | Company information and services |
| `product_catalogue.txt` | Product details, prices and availability |
| `faq.txt` | Frequently asked questions |
| `shipping_policy.txt` | Shipping and delivery policies |
| `payment_policy.txt` | Payment methods and payment-related support |
| `return_refund_policy.txt` | Return, replacement and refund policies |

The FAQ document contains more than 30 frequently asked questions.

## ⚙️ Installation and Setup

### Prerequisites

- Python installed on your system.
- Git installed on your system.
- A Google Gemini API key.

### Step 1: Clone the Repository

```bash
git clone https://github.com/snehatechvision26-hash/juggle-ai-customer-support-chatbot.git
```

### Step 2: Navigate to the Project Directory

```bash
cd juggle-ai-customer-support-chatbot
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the Gemini API Key

Create a `.env` file in the project root directory.

Add:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your own Gemini API key.

**Important:** Never upload your actual `.env` file or API key to GitHub.

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🖥️ Application Screenshots

### 1. Customer Greeting

![Customer Greeting](screenshots/greeting.png)

### 2. Trending Products

![Trending Products](screenshots/Juggle%20AI%20%E2%80%93%20Trending%20Products.png)

### 3. Payment Support

![Payment Support](screenshots/payment_support.png)

### 4. Return and Refund Support

![Return and Refund Support](screenshots/return_refund.png)

### 5. Product Information

![Product Information](screenshots/product_information.png)

## 🎬 Project Demonstration

Watch Juggle AI in action!

The video demonstration showcases the chatbot's interface, AI-powered conversations and key customer support functionalities.

**▶ [Watch the Complete Project Demo on Loom](https://www.loom.com/share/ed0b0daaa6dd4efea95ffefa6e98c0ab)**

## 🚀 Deployment

Juggle AI is deployed using Streamlit Community Cloud.

**🌐 Live Application:** [Launch Juggle AI](https://juggle-ai-customer-support.streamlit.app/)

The application is publicly accessible through its Streamlit deployment URL.

## 🔐 Security Considerations

- API keys are stored in environment variables.
- The `.env` file is excluded from Git tracking.
- The `.env.example` file provides a configuration template.
- Customer banking credentials such as OTPs, CVVs and UPI PINs should never be requested or shared.

## ⚠️ Project Limitations

- Order information is stored in a sample Python dictionary.
- Order tracking does not provide live courier updates.
- The chatbot depends on the configured Gemini API and internet connectivity.
- Product information is limited to the available product catalogue.
- Customer conversations are maintained within the application session.

## 🔮 Future Enhancements

- Database integration for customer and order management.
- Real-time order tracking integration.
- Customer authentication.
- Live human-agent support.
- Multilingual customer support.
- Advanced semantic search and retrieval.
- Improved conversation memory.

## 👩‍💻 Developer

**Project:** Juggle AI – Customer Support Chatbot

**Category:** Artificial Intelligence / Machine Learning

**Programming Language:** Python

**Interface:** Streamlit

**AI Integration:** Google Gemini API

**GitHub Repository:** [Juggle AI – GitHub](https://github.com/snehatechvision26-hash/juggle-ai-customer-support-chatbot)

## 📄 Disclaimer

Juggle is a fictional e-commerce company developed for educational and demonstration purposes. All product information, customer orders and company policies used in this project are sample data.