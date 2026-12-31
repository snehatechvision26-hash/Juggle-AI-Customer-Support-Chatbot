# ==========================================================
# JUGGLE AI — CUSTOMER SUPPORT APPLICATION
# ==========================================================

# ==========================================================
# 1. IMPORT LIBRARIES
# ==========================================================

import streamlit as st
import re

from chatbot import (
    load_knowledge_base,
    chunk_text,
    generate_embeddings,
    search_knowledge_base,
    generate_response
)

from orders import get_order_status
from payments import get_payment_support
from products import load_products, search_products, format_products


# ==========================================================
# 2. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Juggle AI | Your Everything Store",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# 3. CUSTOM CSS — CYBER PURPLE × NEON PINK
# ==========================================================

st.markdown("""
<style>

.stApp {
    background: #10091F;
    color: #F8F4FF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1350px;
}

#MainMenu,
footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* BRAND */

.brand-title {
    font-size: 42px;
    font-weight: 900;
    color: #FFFFFF;
    letter-spacing: -1.5px;
}

.brand-highlight {
    background: linear-gradient(90deg, #A855F7, #F472B6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.brand-caption {
    color: #B9A9D0;
    font-size: 14px;
    margin-top: -8px;
}

/* STATUS */

.status-badge {
    display: inline-block;
    background: rgba(34,197,94,0.12);
    color: #4ADE80;
    padding: 9px 16px;
    border: 1px solid rgba(74,222,128,0.3);
    border-radius: 30px;
    font-size: 12px;
    font-weight: 600;
}

/* WELCOME */

.welcome-box {
    text-align: center;
    padding: 35px 20px;
    border-radius: 22px;
    background: linear-gradient(
        135deg,
        #211536,
        #35134B,
        #17102B
    );
    border: 1px solid #A855F7;
    box-shadow: 0 0 25px rgba(168,85,247,0.18);
    margin-top: 20px;
    margin-bottom: 30px;
}

.welcome-title {
    font-size: 38px;
    font-weight: 900;
    background: linear-gradient(90deg, #C084FC, #F472B6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.welcome-box h3 {
    color: #F0ABFC;
    margin-top: 15px;
}

.welcome-box p {
    color: #E9D5FF;
    font-size: 15px;
    line-height: 1.8;
}

/* SECTION TITLES */

.section-title {
    font-size: 21px;
    font-weight: 750;
    color: #F5EFFF;
    margin-top: 20px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #B9A9D0;
    font-size: 13px;
    margin-bottom: 18px;
}

/* BUTTONS */

div.stButton > button {
    background: linear-gradient(135deg, #28133F, #38164E);
    color: #F8F4FF;
    border: 1px solid #663B85;
    border-radius: 15px;
    padding: 13px 10px;
    min-height: 60px;
    font-weight: 650;
    transition: all 0.3s ease;
}

div.stButton > button:hover {
    background: linear-gradient(135deg, #7928CA, #C02683);
    border-color: #F0ABFC;
    box-shadow: 0 0 15px rgba(168,85,247,0.5);
    transform: translateY(-3px);
    color: white;
}

/* CHAT */

[data-testid="stChatMessage"] {
    background: #211536;
    border: 1px solid #49305F;
    border-radius: 18px;
    padding: 17px;
    margin-bottom: 14px;
}

[data-testid="stChatInput"] {
    background: #211536;
    border: 1px solid #7545A1;
    border-radius: 18px;
}

[data-testid="stChatInput"] textarea {
    color: white;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #170E27;
    border-right: 1px solid #38234D;
}

[data-testid="stSidebar"] * {
    color: #F5EFFF;
}

/* FOOTER */

.footer-text {
    text-align: center;
    color: #A78BBA;
    font-size: 12px;
    padding-top: 30px;
}

/* DIVIDERS */

hr {
    border-color: #38234D;
}

/* PRODUCT DISPLAY */

.product-display {
    background: linear-gradient(145deg, #211536, #351A49);
    border: 1px solid #A855F7;
    border-radius: 25px;
    padding: 70px 20px;
    text-align: center;
    box-shadow: 0 0 25px rgba(168,85,247,0.15);
}

.product-icon {
    font-size: 110px;
}

/* AI LOADING */

.ai-loader {
    text-align: center;
    padding: 25px;
    background: #211536;
    border: 1px solid #7545A1;
    border-radius: 20px;
    margin: 15px 0;
}

.ai-loader-icon {
    font-size: 55px;
    animation: pulse 1.2s infinite;
}

@keyframes pulse {
    0% {
        transform: scale(1);
        filter: drop-shadow(0 0 3px #A855F7);
    }

    50% {
        transform: scale(1.15);
        filter: drop-shadow(0 0 15px #F472B6);
    }

    100% {
        transform: scale(1);
        filter: drop-shadow(0 0 3px #A855F7);
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 4. INITIALIZE CHATBOT
# ==========================================================

@st.cache_resource
def initialize_chatbot():

    knowledge = load_knowledge_base()

    chunks = chunk_text(knowledge)

    vectorizer, embeddings = generate_embeddings(chunks)

    return chunks, vectorizer, embeddings


try:

    with st.spinner("Initializing Juggle AI..."):

        chunks, vectorizer, embeddings = initialize_chatbot()

except Exception as error:

    st.error(
        "Unable to initialize Juggle AI. "
        "Please check your API configuration and knowledge base."
    )

    st.stop()


# ==========================================================
# 5. SESSION STATE
# ==========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "customer_name" not in st.session_state:
    st.session_state.customer_name = None

if "pending_query" not in st.session_state:
    st.session_state.pending_query = None

if "page" not in st.session_state:
    st.session_state.page = "home"

if "selected_product" not in st.session_state:
    st.session_state.selected_product = None


# ==========================================================
# 6. SIDEBAR — JUGGLE AI
# ==========================================================

with st.sidebar:
    st.markdown("""
<div style="text-align:center;">
    <div style="font-size:42px;">🛍️</div>
    <h1 style="
        margin:0;
        color:#C084FC;
        font-size:34px;
        font-weight:900;">
        JUGGLE
    </h1>
    <p style="
        color:#C4B5FD;
        font-size:10px;
        letter-spacing:3px;">
        YOUR EVERYTHING STORE
    </p>
    <span style="color:#4ADE80; font-size:11px;">
        ● AI ASSISTANT ONLINE
    </span>
</div>
""", unsafe_allow_html=True)

    st.divider()

    st.markdown("### 🛍️ Life's Easier with Juggle!")

    st.caption("Your shopping companion for:")

    st.markdown("""
    📦 Easy Order Tracking

    🛍️ Effortless Product Discovery

    💳 Hassle-Free Payment Support

    ↩️ Quick Returns & Refunds
    """)

    st.markdown("""
    <div style="
        background:#321A46;
        border-left:3px solid #C084FC;
        padding:10px;
        border-radius:8px;
        color:#F0ABFC;
        font-size:12px;">
        Everything you need, all under one roof. 💜
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### 🛟 Need Extra Help?")

    st.markdown("""
    📧 **support@juggle.example**

    🤖 AI assistance available 24/7
    """)

    st.divider()

    st.markdown("### 🧹 Ready for a Fresh Start?")

    if st.button("✨ Clear Conversation", use_container_width=True):

        st.session_state.messages = []
        st.session_state.customer_name = None
        st.session_state.pending_query = None

        st.rerun()
        st.markdown("""
<div style="text-align:center;">
    <p>MADE WITH 💜 BY JUGGLE AI</p>
    <br>
    <span style="color:#F472B6;">
        ✦ SMARTER SUPPORT. HAPPIER SHOPPING. ✦
    </span>
</div>
""", unsafe_allow_html=True)


# ==========================================================
# 7. MAIN HEADER
# ==========================================================

header_col1, header_col2 = st.columns([3, 1])

with header_col1:

    st.markdown(
        '<div class="brand-title">'
        'Juggle <span class="brand-highlight">AI.</span>'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-caption">'
        'Your Everything Store | Intelligent Customer Support'
        '</div>',
        unsafe_allow_html=True
    )

with header_col2:

    st.markdown(
        '<div style="text-align:right; padding-top:12px;">'
        '<span class="status-badge">● AI Assistant Online</span>'
        '</div>',
        unsafe_allow_html=True
    )

st.divider()


# ==========================================================
# 8. PRODUCT ICONS
# ==========================================================

product_icons = {

    "Juggle AirBuds Pro": "🎧",

    "Juggle SmartWatch X": "⌚",

    "Juggle PowerBank 20000": "🔋",

    "Classic Cotton T-Shirt": "👕",

    "Urban Casual Hoodie": "🧥",

    "Everyday Sneakers": "👟",

    "Juggle Electric Kettle": "☕",

    "Compact Storage Organizer": "🗄️",

    "Daily Care Face Wash": "🧴",

    "Hydrating Body Lotion": "🧴",

    "Urban Laptop Backpack": "🎒",

    "Classic Analog Watch": "⌚"

}


# ==========================================================
# 9. PRODUCT DATA
# ==========================================================

products = load_products()


# ==========================================================
# 10. PRODUCT DETAILS PAGE
# ==========================================================

if st.session_state.page == "product":

    product = st.session_state.selected_product

    # SAFETY CHECK

    if product is None:

        st.session_state.page = "home"

        st.rerun()

    icon = product_icons.get(product["name"], "🛍️")

    if st.button("← Back to Home"):

        st.session_state.page = "home"

        st.session_state.selected_product = None

        st.rerun()

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            f"""
            <div class="product-display">

                <div class="product-icon">
                    {icon}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(f"## {product['name']}")

        st.caption(product["category"])

        st.markdown(
            f"<h1 style='color:#F0ABFC;'>₹{product['price']:,}</h1>",
            unsafe_allow_html=True
        )

        st.markdown("### Product Description")

        st.write(product["features"])

        st.markdown("### Availability")

        st.write(f"🟢 {product['availability']}")

        st.caption(f"Product ID: {product['id']}")

    st.divider()

    st.markdown(
        '<div class="footer-text">'
        'Powered by Juggle AI | Your Everything Store 🛍️'
        '</div>',
        unsafe_allow_html=True
    )


# ==========================================================
# 11. HOMEPAGE
# ==========================================================

elif st.session_state.page == "home":

        # ------------------------------------------------------
    # 11.1 WELCOME SECTION
    # ------------------------------------------------------
    st.markdown("""
<div class="welcome-box">
    <h1 class="welcome-title">🛍️ Welcome to Juggle!</h1>
    <h3>Your World. Your Choices. Your Juggle. ✨</h3>
    <p>
        Discover exciting finds, explore your favourites,
        and bring everything you love together in one place.
    </p>
</div>
""", unsafe_allow_html=True)


    # ------------------------------------------------------
    # 11.2 FEATURED PRODUCTS
    # ------------------------------------------------------

    st.markdown("## 🔥 Trending at Juggle")

    st.caption(
        "Handpicked finds. Everyday favourites. All in one place."
    )

    cols = st.columns(3)

    for i, product in enumerate(products):

        with cols[i % 3]:

            icon = product_icons.get(
                product["name"],
                "🛍️"
            )

            if st.button(
                f"{icon}  {product['name']}\n\n"
                f"₹{product['price']:,}\n\n"
                f"View Product →",

                key=f"product_{product['id']}",

                use_container_width=True
            ):

                st.session_state.selected_product = product

                st.session_state.page = "product"

                st.rerun()


    st.divider()


    # ======================================================
    # 12. QUICK ACTION CARDS
    # ======================================================

    st.markdown(
        '<div class="section-title">'
        'How can we help you?'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Choose a service or type your question below.'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4, col5 = st.columns(5)

    quick_actions = [

        (col1, "📦 Order Support", "Track my order"),

        (col2, "💳 Payments", "I need payment support"),

        (col3, "↩️ Returns", "What is your return policy?"),

        (col4, "🛍️ Products", "Show me your products"),

        (col5, "💬 General Help", "What can you help me with?")

    ]

    for column, label, question in quick_actions:

        with column:

            if st.button(label, use_container_width=True):

                st.session_state.pending_query = question

                st.rerun()


    st.divider()


    # ======================================================
    # 13. CHAT HISTORY
    # ======================================================

    st.markdown(
        '<div class="section-title">'
        '💬 Chat with Juggle AI'
        '</div>',
        unsafe_allow_html=True
    )

    for message in st.session_state.messages:

        avatar = (
            "🛍️"
            if message["role"] == "assistant"
            else "👤"
        )

        with st.chat_message(
            message["role"],
            avatar=avatar
        ):

            st.markdown(message["content"])


    # ======================================================
    # 14. CUSTOMER INPUT
    # ======================================================

    query = st.chat_input(
        "Type your message here..."
    )

    if st.session_state.pending_query:

        query = st.session_state.pending_query

        st.session_state.pending_query = None


    # ======================================================
    # 15. CHATBOT RESPONSE — AI + RAG
    # ======================================================

    if query:

        query = query.strip()

        if query:

            # DISPLAY USER MESSAGE

            st.session_state.messages.append({

                "role": "user",

                "content": query

            })

            with st.chat_message("user", avatar="👤"):

                st.markdown(query)


            # GENERATE ASSISTANT RESPONSE

            with st.chat_message("assistant", avatar="🛍️"):

                with st.spinner("🤖 Juggle AI is thinking..."):

                    try:

                        lower_query = query.lower().strip()

                        answer = ""

                        # ----------------------------------
                        # A. ORDER TRACKING
                        # ----------------------------------

                        order_match = re.search(
                            r"JUG\d+",
                            query.upper()
                        )

                        if order_match:

                            order_id = order_match.group()

                            order = get_order_status(order_id)

                            if order:

                                if isinstance(order, dict):

                                    answer = (
                                        f"📦 **Order Details**\n\n"
                                        f"**Order ID:** {order_id}\n\n"
                                        f"**Product:** {order.get('product', 'Not available')}\n\n"
                                        f"**Status:** {order.get('status', 'Not available')}\n\n"
                                        f"**Expected Delivery:** "
                                        f"{order.get('expected_delivery', 'Not available')}"
                                    )

                                else:

                                    answer = str(order)

                            else:

                                answer = (
                                    f"Sorry! I couldn't find order **{order_id}**. "
                                    "Please check your Order ID and try again."
                                )


                        # ----------------------------------
                        # B. ORDER SUPPORT WITHOUT ORDER ID
                        # ----------------------------------

                        elif any(word in lower_query for word in [
                            "track my order",
                            "track order",
                            "order status",
                            "where is my order"
                        ]):

                            answer = (
                                "📦 I'd be happy to help you track your order!\n\n"
                                "Please enter your Order ID. "
                                "It should look something like **JUG101**."
                            )


                        # ----------------------------------
                        # C. PAYMENT SUPPORT
                        # ----------------------------------

                        elif any(word in lower_query for word in [
                            "payment",
                            "transaction",
                            "upi",
                            "paid",
                            "payment failed",
                            "refund payment"
                        ]):

                            payment_result = get_payment_support(query)

                            if isinstance(payment_result, dict):

                                answer = (
                                    f"💳 **Payment Assistance**\n\n"
                                    f"{payment_result.get('message', '')}\n\n"
                                    f"**Suggested Solution:**\n"
                                    f"{payment_result.get('solution', '')}"
                                )

                            else:

                                answer = str(payment_result)


                        # ----------------------------------
                        # D. EXIT / GOODBYE
                        # ----------------------------------

                        elif lower_query in [
                            "bye",
                            "goodbye",
                            "exit",
                            "quit",
                            "see you"
                        ]:

                            answer = (
                                "Thank you for shopping with Juggle! 💜\n\n"
                                "Have a wonderful day. "
                                "I'm always here whenever you need help!"
                            )


                        # ----------------------------------
                        # E. CUSTOMER NAME
                        # ----------------------------------

                        elif re.search(
                            r"(my name is|this is|i am|i'm)\s+([a-zA-Z]+)",
                            lower_query
                        ):

                            name_match = re.search(
                                r"(?:my name is|this is|i am|i'm)\s+([a-zA-Z]+)",
                                query,
                                re.IGNORECASE
                            )

                            st.session_state.customer_name = (
                                name_match.group(1).title()
                            )

                            answer = (
                                f"Nice to meet you, "
                                f"**{st.session_state.customer_name}!** 💜\n\n"
                                "Welcome to Juggle. How can I help you today?"
                            )


                        elif "what is my name" in lower_query:

                            if st.session_state.customer_name:

                                answer = (
                                    f"Your name is "
                                    f"**{st.session_state.customer_name}**! 😊"
                                )

                            else:

                                answer = (
                                    "I don't know your name yet! "
                                    "Tell me your name so I can remember it "
                                    "during this conversation. 😊"
                                )


                        # ----------------------------------
                        # F. GREETINGS
                        # ----------------------------------

                        elif re.search(
                            r"\b(hi|hello|hey|good morning|good afternoon|good evening)\b",
                            lower_query
                        ):

                            if st.session_state.customer_name:

                                answer = (
                                    f"Hello "
                                    f"**{st.session_state.customer_name}!** 💜\n\n"
                                    "Welcome back to Juggle! "
                                    "How can I assist you today?"
                                )

                            else:

                                answer = (
                                    "Hello! 👋 Welcome to Juggle!\n\n"
                                    "I'm your AI shopping assistant. "
                                    "How can I help you today?"
                                )


                        # ----------------------------------
                        # G. HOW ARE YOU
                        # ----------------------------------

                        elif "how are you" in lower_query:

                            answer = (
                                "I'm doing great! 💜\n\n"
                                "I'm ready to help you with orders, "
                                "payments, products, returns and more!"
                            )


                        # ----------------------------------
                        # H. PRODUCT SEARCH
                        # ----------------------------------

                        elif any(word in lower_query for word in [
                            "product",
                            "products",
                            "buy",
                            "price",
                            "show me",
                            "looking for",
                            "shopping",
                            "under ₹",
                            "under rs",
                            "below ₹",
                            "below rs"
                        ]):

                            max_price = None

                            budget_match = re.search(
                                r"(?:under|below|less than)\s*(?:₹|rs\.?\s*)?([\d,]+)",
                                lower_query
                            )

                            if budget_match:

                                max_price = int(
                                    budget_match.group(1).replace(",", "")
                                )


                            category = None

                            categories = [
                                "electronics",
                                "fashion",
                                "home and kitchen",
                                "beauty and personal care",
                                "bags and accessories"
                            ]

                            for item in categories:

                                if item in lower_query:

                                    category = item

                                    break


                            matching_products = search_products(
                                max_price=max_price,
                                category=category
                            )

                            answer = format_products(
                                matching_products
                            )


                        # ----------------------------------
                        # I. AI + RAG FALLBACK
                        # ----------------------------------

                        else:

                            relevant_chunks = search_knowledge_base(
                                query,
                                chunks,
                                vectorizer,
                                embeddings
                            )

                            answer = generate_response(
                                query,
                                relevant_chunks
                            )

                            if not answer:

                                answer = (
                                    "I'm sorry, I couldn't find a clear answer. "
                                    "Could you please rephrase your question?"
                                )


                    except Exception as error:

                        print("Chatbot Error:", error)

                        answer = (
                            "I'm sorry! I'm experiencing high demand right now. "
                            "Please try again in a moment. 💜"
                        )


                # DISPLAY ASSISTANT RESPONSE

                st.markdown(answer)


            # SAVE ASSISTANT MESSAGE

            st.session_state.messages.append({

                "role": "assistant",

                "content": answer

            })


            # REFRESH CHAT HISTORY

            st.rerun()


    # ======================================================
    # 16. FOOTER
    # ======================================================
    st.markdown("""
<div class="footer">
    Powered by Juggle AI | Your Everything Store 🛍️
    <br>
    Intelligent Customer Support Experience
</div>
""", unsafe_allow_html=True)