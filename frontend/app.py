
import uuid
import requests
import streamlit as st

# =========================================================
# CONFIGURATION
# =========================================================

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# SESSION STATE
# =========================================================

DEFAULTS = {
    "token": None,
    "user_email": None,
    "documents": [],
    "chat_session_id": str(uuid.uuid4()),
    "chat_messages": [],
    "conversations": []
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def get_headers():
    return {
        "Authorization": f"Bearer {st.session_state.token}"
    }


def api_get(endpoint, timeout=30):
    return requests.get(
        f"{API_URL}{endpoint}",
        headers=get_headers(),
        timeout=timeout
    )


def api_post(endpoint, json_data=None, timeout=120, files=None):
    return requests.post(
        f"{API_URL}{endpoint}",
        headers=get_headers(),
        json=json_data,
        files=files,
        timeout=timeout
    )


def show_error(response):
    try:
        error = response.json()
        st.error(error.get("detail", error))
    except (ValueError, AttributeError):
        st.error(response.text or "Request failed.")


def load_documents():
    try:
        response = api_get("/documents/")

        if response.status_code == 200:
            data = response.json()
            st.session_state.documents = data.get("documents", [])
            return True

        show_error(response)

    except requests.RequestException as error:
        st.error(f"Connection error: {error}")

    return False


def get_document_options():
    return {
        doc["original_filename"]: doc["document_id"]
        for doc in st.session_state.documents
        if doc.get("document_id") and doc.get("original_filename")
    }


def reset_session():
    st.session_state.token = None
    st.session_state.user_email = None
    st.session_state.documents = []
    st.session_state.chat_messages = []
    st.session_state.conversations = []
    st.session_state.chat_session_id = str(uuid.uuid4())


# =========================================================
# HEADER
# =========================================================

st.title("📚 DocuMind AI")

st.markdown(
    "### Intelligent Document Analysis and Retrieval Platform"
)

st.caption(
    "Upload documents • Ask questions • Extract information "
    "• Generate summaries • Compare documents"
)

st.divider()


# =========================================================
# AUTHENTICATION
# =========================================================

if not st.session_state.token:

    login_tab, register_tab = st.tabs([
        "🔐 Login",
        "📝 Register"
    ])

    # -----------------------------------------------------
    # LOGIN
    # -----------------------------------------------------

    with login_tab:

        st.subheader("Welcome Back")

        email = st.text_input("Email", key="login_email")

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login", use_container_width=True):

            if not email.strip() or not password:
                st.warning("Enter your email and password.")

            else:
                try:
                    response = requests.post(
                        f"{API_URL}/auth/login",
                        json={
                            "email": email.strip(),
                            "password": password
                        },
                        timeout=30
                    )

                    if response.status_code == 200:

                        data = response.json()

                        st.session_state.token = data["access_token"]
                        st.session_state.user_email = email.strip()

                        st.success("Login successful!")
                        st.rerun()

                    else:
                        show_error(response)

                except requests.RequestException as error:
                    st.error(f"Login failed: {error}")

    # -----------------------------------------------------
    # REGISTER
    # -----------------------------------------------------

    with register_tab:

        st.subheader("Create Your Account")

        username = st.text_input(
            "Username",
            key="register_username"
        )

        new_email = st.text_input(
            "Email",
            key="register_email"
        )

        new_password = st.text_input(
            "Password",
            type="password",
            key="register_password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )

        if st.button("Register", use_container_width=True):

            if not username.strip() or not new_email.strip() or not new_password:
                st.warning("Please fill in all fields.")

            elif "@" not in new_email or "." not in new_email.split("@")[-1]:
                st.warning("Enter a valid email address.")

            elif len(new_password) < 8:
                st.warning("Password must contain at least 8 characters.")

            elif new_password != confirm_password:
                st.warning("Passwords do not match.")

            else:
                try:
                    response = requests.post(
                        f"{API_URL}/auth/register",
                        json={
                            "username": username.strip(),
                            "email": new_email.strip(),
                            "password": new_password
                        },
                        timeout=30
                    )

                    if response.status_code in (200, 201):
                        st.success(
                            "Registration successful! Please log in."
                        )
                    else:
                        show_error(response)

                except requests.RequestException as error:
                    st.error(f"Registration failed: {error}")


# =========================================================
# AUTHENTICATED DASHBOARD
# =========================================================

else:

    # =====================================================
    # SIDEBAR
    # =====================================================

    with st.sidebar:

        st.title("📚 DocuMind AI")

        st.success("Authenticated")

        st.write(f"**Account:** {st.session_state.user_email}")

        if st.button("Logout", use_container_width=True):
            reset_session()
            st.rerun()

        st.divider()

        if st.button("🔄 Refresh Documents", use_container_width=True):
            if load_documents():
                st.success("Documents refreshed.")

        st.caption("AI-powered document intelligence")

    # =====================================================
    # LOAD DOCUMENTS
    # =====================================================

    if not st.session_state.documents:
        load_documents()

    document_options = get_document_options()

    # =====================================================
    # DASHBOARD TABS
    # =====================================================

    tabs = st.tabs([
        "🏠 Dashboard",
        "📤 Upload & Index",
        "🤖 AI Chat",
        "📜 History",
        "📝 Summary",
        "🔍 Extraction",
        "⚖️ Comparison",
        "📊 Evaluation",
        "🛡️ Hallucination"
    ])

    # =====================================================
    # 1. DASHBOARD
    # =====================================================

    with tabs[0]:

        st.header("Dashboard")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Uploaded Documents",
            len(st.session_state.documents)
        )

        col2.metric(
            "Chat Messages",
            len(st.session_state.chat_messages)
        )

        col3.metric(
            "Active Session",
            "Active"
        )

        st.divider()

        st.subheader("Your Documents")

        if document_options:

            st.dataframe(
                st.session_state.documents,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No documents uploaded yet.")

        st.markdown(
            """
            **Available features**

            - Secure document upload and indexing
            - RAG-based document question answering
            - Conversation history
            - AI-powered document summarization
            - Information extraction
            - Document comparison
            - Retrieval evaluation
            - Hallucination detection
            """
        )

    # =====================================================
    # 2. UPLOAD AND INDEX DOCUMENTS
    # =====================================================

    with tabs[1]:

        st.header("Upload and Index Documents")

        uploaded_file = st.file_uploader(
            "Choose a PDF, DOCX or TXT file",
            type=["pdf", "docx", "txt"]
        )

        if uploaded_file:

            st.info(f"Selected: {uploaded_file.name}")

            if st.button("Upload Document", use_container_width=True):

                try:
                    response = api_post(
                        "/documents/upload",
                        files={
                            "file": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                uploaded_file.type
                            )
                        }
                    )

                    if response.status_code in (200, 201):

                        result = response.json()

                        st.success("Document uploaded successfully!")

                        st.json(result)

                        st.session_state.documents = []
                        load_documents()

                    else:
                        show_error(response)

                except requests.RequestException as error:
                    st.error(f"Upload failed: {error}")

        st.divider()

        st.subheader("Process and Index")

        if document_options:

            selected_name = st.selectbox(
                "Select a document",
                list(document_options.keys()),
                key="index_document"
            )

            selected_id = document_options[selected_name]

            col1, col2 = st.columns(2)

            with col1:

                if st.button("Process Document", use_container_width=True):

                    try:
                        response = api_post(
                            f"/documents/{selected_id}/process"
                        )

                        if response.status_code == 200:
                            st.success("Document processed successfully!")
                            st.json(response.json())
                        else:
                            show_error(response)

                    except requests.RequestException as error:
                        st.error(str(error))

            with col2:

                if st.button("Generate Embeddings & Index", use_container_width=True):

                    with st.spinner("Generating embeddings and indexing..."):

                        try:
                            response = api_post(
                                f"/documents/{selected_id}/index"
                            )

                            if response.status_code == 200:
                                st.success("Document indexed successfully!")
                                st.json(response.json())
                            else:
                                show_error(response)

                        except requests.RequestException as error:
                            st.error(str(error))

            st.divider()

            if st.button("Delete Selected Document", use_container_width=True):

                try:
                    response = requests.delete(
                        f"{API_URL}/documents/{selected_id}",
                        headers=get_headers(),
                        timeout=30
                    )

                    if response.status_code == 200:
                        st.success("Document deleted successfully!")
                        st.session_state.documents = []
                        st.rerun()
                    else:
                        show_error(response)

                except requests.RequestException as error:
                    st.error(str(error))

        else:
            st.info("Upload a document first.")

    # =====================================================
    # 3. AI DOCUMENT CHAT
    # =====================================================

    with tabs[2]:

        st.header("🤖 Chat with Your Documents")

        if document_options:

            selected_name = st.selectbox(
                "Choose a document",
                list(document_options.keys()),
                key="chat_document"
            )

            selected_id = document_options[selected_name]

            st.caption(
                f"Session ID: {st.session_state.chat_session_id}"
            )

            col1, col2 = st.columns(2)

            with col1:

                if st.button("New Conversation"):
                    st.session_state.chat_session_id = str(uuid.uuid4())
                    st.session_state.chat_messages = []
                    st.rerun()

            with col2:

                top_k = st.selectbox(
                    "Retrieved chunks",
                    [1, 2, 3, 5, 10],
                    index=2
                )

            # Display messages
            for message in st.session_state.chat_messages:

                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

            question = st.chat_input(
                "Ask anything about your document..."
            )

            if question:

                st.session_state.chat_messages.append({
                    "role": "user",
                    "content": question
                })

                with st.chat_message("user"):
                    st.markdown(question)

                with st.chat_message("assistant"):

                    with st.spinner("Searching and generating answer..."):

                        try:
                            response = api_post(
                                "/chat/ask",
                                json_data={
                                    "question": question,
                                    "document_id": selected_id,
                                    "session_id": st.session_state.chat_session_id,
                                    "top_k": top_k
                                }
                            )

                            if response.status_code == 200:

                                result = response.json()

                                answer = result.get(
                                    "answer",
                                    "No answer generated."
                                )

                                st.markdown(answer)

                                sources = result.get("sources", [])

                                if sources:

                                    with st.expander("📚 View Sources"):

                                        for index, source in enumerate(sources, 1):
                                            st.markdown(f"**Source {index}**")
                                            st.write(source)

                                st.session_state.chat_messages.append({
                                    "role": "assistant",
                                    "content": answer
                                })

                            else:
                                show_error(response)
                                st.session_state.chat_messages.pop()

                        except requests.RequestException as error:
                            st.error(f"Chat failed: {error}")
                            st.session_state.chat_messages.pop()

        else:
            st.warning("Upload and index a document before starting a chat.")

    # =====================================================
    # 4. CONVERSATION HISTORY
    # =====================================================

    with tabs[3]:

        st.header("Conversation History")

        if st.button("Load Previous Conversations"):

            try:
                response = api_get("/conversations/")

                if response.status_code == 200:
                    st.session_state.conversations = response.json().get(
                        "conversations", []
                    )
                else:
                    show_error(response)

            except requests.RequestException as error:
                st.error(str(error))

        conversations = st.session_state.conversations

        if conversations:

            session_options = [
                item["session_id"]
                for item in conversations
            ]

            selected_session = st.selectbox(
                "Select a conversation",
                session_options
            )

            col1, col2 = st.columns(2)

            with col1:

                if st.button("View Conversation"):

                    try:
                        response = api_post(
                            "/conversations/history",
                            json_data={
                                "session_id": selected_session,
                                "max_messages": 100
                            }
                        )

                        if response.status_code == 200:

                            messages = response.json().get("messages", [])

                            st.subheader("Messages")

                            for message in messages:
                                role = message.get("role", "assistant")
                                content = message.get("content", "")

                                with st.chat_message(role):
                                    st.write(content)

                        else:
                            show_error(response)

                    except requests.RequestException as error:
                        st.error(str(error))

            with col2:

                if st.button("Delete Conversation"):

                    try:
                        response = requests.delete(
                            f"{API_URL}/conversations/{selected_session}",
                            headers=get_headers(),
                            timeout=30
                        )

                        if response.status_code == 200:
                            st.success("Conversation deleted.")
                            st.session_state.conversations = []
                            st.rerun()
                        else:
                            show_error(response)

                    except requests.RequestException as error:
                        st.error(str(error))

        else:
            st.info("Click Load Previous Conversations to view your history.")

    # =====================================================
    # 5. DOCUMENT SUMMARIZATION
    # =====================================================

    with tabs[4]:

        st.header("📝 Document Summarization")

        if document_options:

            selected_name = st.selectbox(
                "Select document",
                list(document_options.keys()),
                key="summary_document"
            )

            selected_id = document_options[selected_name]

            if st.button("Generate Summary", use_container_width=True):

                with st.spinner("Generating document summary..."):

                    try:
                        response = api_post(
                            f"/summaries/{selected_id}"
                        )

                        if response.status_code == 200:

                            result = response.json()

                            st.success("Summary generated successfully!")

                            st.subheader(result.get("filename", "Document Summary"))

                            st.write(result.get("summary"))

                        else:
                            show_error(response)

                    except requests.RequestException as error:
                        st.error(str(error))

        else:
            st.info("Upload a document first.")

    # =====================================================
    # 6. INFORMATION EXTRACTION
    # =====================================================

    with tabs[5]:

        st.header("🔍 Information Extraction")

        if document_options:

            selected_name = st.selectbox(
                "Select document",
                list(document_options.keys()),
                key="extraction_document"
            )

            selected_id = document_options[selected_name]

            query = st.text_area(
                "What information do you want to extract?",
                placeholder="Example: How many annual paid leave days are provided?"
            )

            if st.button("Extract Information", use_container_width=True):

                if not query.strip():
                    st.warning("Enter an extraction query.")

                else:

                    with st.spinner("Extracting information..."):

                        try:
                            response = api_post(
                                "/extraction/extract",
                                json_data={
                                    "document_id": selected_id,
                                    "query": query
                                }
                            )

                            if response.status_code == 200:

                                result = response.json()

                                st.success("Information extracted!")

                                st.write(
                                    result.get("extracted_information")
                                )

                            else:
                                show_error(response)

                        except requests.RequestException as error:
                            st.error(str(error))

        else:
            st.info("Upload a document first.")

    # =====================================================
    # 7. DOCUMENT COMPARISON
    # =====================================================

    with tabs[6]:

        st.header("⚖️ Document Comparison")

        if len(document_options) >= 2:

            names = list(document_options.keys())

            col1, col2 = st.columns(2)

            with col1:
                document_1 = st.selectbox(
                    "First document",
                    names,
                    key="comparison_doc1"
                )

            with col2:
                document_2 = st.selectbox(
                    "Second document",
                    names,
                    index=1,
                    key="comparison_doc2"
                )

            if st.button("Compare Documents", use_container_width=True):

                if document_1 == document_2:
                    st.warning("Please select two different documents.")

                else:

                    with st.spinner("Comparing documents..."):

                        try:
                            response = api_post(
                                "/comparison/compare",
                                json_data={
                                    "document_id_1": document_options[document_1],
                                    "document_id_2": document_options[document_2]
                                }
                            )

                            if response.status_code == 200:

                                result = response.json()

                                st.success("Comparison completed!")

                                st.write("**Document 1:**", result.get("document_1"))
                                st.write("**Document 2:**", result.get("document_2"))

                                st.subheader("Comparison Results")

                                st.write(result.get("comparison"))

                            else:
                                show_error(response)

                        except requests.RequestException as error:
                            st.error(str(error))

        else:
            st.info("Upload at least two documents to compare them.")

    # =====================================================
    # 8. RETRIEVAL EVALUATION
    # =====================================================

    with tabs[7]:

        st.header("📊 RAG Retrieval Evaluation")

        if document_options:

            selected_name = st.selectbox(
                "Select document",
                list(document_options.keys()),
                key="evaluation_document"
            )

            selected_id = document_options[selected_name]

            evaluation_question = st.text_input(
                "Evaluation question",
                placeholder="Example: How many annual leave days are provided?"
            )

            keywords_text = st.text_input(
                "Expected keywords (comma-separated)",
                placeholder="18 days, annual paid leave"
            )

            evaluation_top_k = st.slider(
                "Top K",
                min_value=1,
                max_value=10,
                value=3
            )

            if st.button("Evaluate Retrieval", use_container_width=True):

                keywords = [
                    item.strip()
                    for item in keywords_text.split(",")
                    if item.strip()
                ]

                if not evaluation_question.strip() or not keywords:
                    st.warning("Enter a question and expected keywords.")

                else:

                    try:
                        response = api_post(
                            "/evaluation/retrieval",
                            json_data={
                                "question": evaluation_question,
                                "document_id": selected_id,
                                "expected_keywords": keywords,
                                "top_k": evaluation_top_k
                            }
                        )

                        if response.status_code == 200:

                            result = response.json()

                            st.success("Retrieval evaluation completed!")

                            st.json(result.get("evaluation"))

                        else:
                            show_error(response)

                    except requests.RequestException as error:
                        st.error(str(error))

        else:
            st.info("Upload and index a document first.")

    # =====================================================
    # 9. HALLUCINATION DETECTION
    # =====================================================

    with tabs[8]:

        st.header("🛡️ Hallucination Detection")

        st.write(
            "Check whether an AI-generated answer is supported by "
            "the supplied document context."
        )

        answer = st.text_area(
            "AI-generated answer",
            placeholder="Enter the answer you want to verify."
        )

        context = st.text_area(
            "Reference context",
            placeholder="Enter the original document context."
        )

        if st.button("Check Hallucination", use_container_width=True):

            if not answer.strip() or not context.strip():
                st.warning("Enter both an answer and reference context.")

            else:

                with st.spinner("Checking answer against context..."):

                    try:
                        response = api_post(
                            "/hallucination/check",
                            json_data={
                                "answer": answer,
                                "context": context
                            }
                        )

                        if response.status_code == 200:

                            result = response.json()

                            st.success("Hallucination check completed!")

                            st.subheader("Detection Result")

                            st.write(result.get("result"))

                        else:
                            show_error(response)

                    except requests.RequestException as error:
                        st.error(str(error))


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "DocuMind AI | Python • FastAPI • PostgreSQL • ChromaDB "
    "• Sentence Transformers • Gemini • Streamlit"
)
