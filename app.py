import time

import streamlit as st

from src.generation.rag_generator import answer_policy_question


# ============================================================
# Page configuration
# ============================================================

st.set_page_config(
    page_title="Enterprise Policy Copilot",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# Custom styling
# ============================================================

st.markdown(
    """
    <style>
        .main-title {
            font-size: 2.4rem;
            font-weight: 700;
            margin-bottom: 0;
        }

        .subtitle {
            font-size: 1.05rem;
            color: #9ca3af;
            margin-top: 0.2rem;
            margin-bottom: 2rem;
        }

        .status-box {
            padding: 0.8rem 1rem;
            border-radius: 10px;
            background-color: rgba(34, 197, 94, 0.10);
            border: 1px solid rgba(34, 197, 94, 0.30);
            margin-bottom: 1rem;
        }

        .footer {
            margin-top: 3rem;
            font-size: 0.85rem;
            color: #9ca3af;
        }

        div.stButton > button {
            min-height: 72px;
            text-align: left;
            white-space: normal;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Session state
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_sources" not in st.session_state:
    st.session_state.last_sources = []

if "example_question" not in st.session_state:
    st.session_state.example_question = None

if "last_response_time" not in st.session_state:
    st.session_state.last_response_time = None

if "last_source_count" not in st.session_state:
    st.session_state.last_source_count = 0

if "last_query_status" not in st.session_state:
    st.session_state.last_query_status = "Ready"


# ============================================================
# Helper functions
# ============================================================

def display_sources(sources: list[dict]) -> None:
    """
    Display RAG supporting sources safely.
    """

    if not sources:
        st.warning("No supporting sources were returned.")
        return

    with st.expander(
        "📚 View supporting sources",
        expanded=True,
    ):
        for source in sources:

            source_number = source.get("source_number", "?")
            document_title = source.get(
                "document_title",
                "Unknown document",
            )
            section_title = source.get(
                "section_title",
                "Unknown section",
            )
            document_id = source.get(
                "document_id",
                "N/A",
            )
            document_version = source.get(
                "document_version",
                "N/A",
            )
            source_file = source.get(
                "source_file",
                "N/A",
            )

            raw_score = source.get("score", 0)

            try:
                score = float(raw_score)
            except (TypeError, ValueError):
                score = 0.0

            st.markdown(
                f"""
**[Source {source_number}] {document_title}**

**Section:** {section_title}  
**Document ID:** {document_id}  
**Version:** {document_version}  
**Source file:** `{source_file}`  
**Retrieval score:** `{score:.4f}`
"""
            )

            st.markdown("---")


# ============================================================
# Sidebar
# ============================================================

with st.sidebar:

    st.title("🏢 Policy Copilot")

    st.caption(
        "Enterprise Retrieval-Augmented Generation system"
    )

    st.markdown("---")

    # --------------------------------------------------------
    # System status
    # --------------------------------------------------------

    st.subheader("System Status")

    st.markdown(
        """
        <div class="status-box">
            🟢 <strong>RAG System Online</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # Architecture
    # --------------------------------------------------------

    st.markdown("### Architecture")

    st.markdown(
        """
**Retrieval**
- Azure AI Search
- Hybrid Search
- Vector Search
- Keyword Search

**AI Models**
- GPT-5.1
- text-embedding-3-small

**Application**
- Python
- Streamlit
        """
    )

    st.markdown("---")

    # --------------------------------------------------------
    # Knowledge base
    # --------------------------------------------------------

    st.markdown("### Knowledge Base")

    st.metric(
        label="Policy Documents",
        value="8",
    )

    st.metric(
        label="Indexed Chunks",
        value="46",
    )

    st.markdown("---")

    # --------------------------------------------------------
    # System metrics
    # --------------------------------------------------------

    st.markdown("### System Metrics")

    if st.session_state.last_response_time is not None:
        response_display = (
            f"{st.session_state.last_response_time:.2f} s"
        )
    else:
        response_display = "—"

    st.metric(
        label="Last Response Time",
        value=response_display,
    )

    st.metric(
        label="Sources Used",
        value=st.session_state.last_source_count,
    )

    st.metric(
        label="Retrieval Mode",
        value="Hybrid",
    )

    st.metric(
        label="Query Status",
        value=st.session_state.last_query_status,
    )

    st.markdown("---")

    # --------------------------------------------------------
    # Capabilities
    # --------------------------------------------------------

    st.markdown("### Capabilities")

    st.markdown(
        """
✓ Grounded answers  
✓ Source citations  
✓ Hybrid retrieval  
✓ Relevance filtering  
✓ Hallucination guardrails  
✓ Enterprise policy search
        """
    )

    st.markdown("---")

    # --------------------------------------------------------
    # Clear conversation
    # --------------------------------------------------------

    if st.button(
        "🗑️ Clear conversation",
        use_container_width=True,
    ):
        st.session_state.messages = []
        st.session_state.last_sources = []
        st.session_state.example_question = None
        st.session_state.last_response_time = None
        st.session_state.last_source_count = 0
        st.session_state.last_query_status = "Ready"
        st.rerun()


# ============================================================
# Header
# ============================================================

st.markdown(
    """
    <div class="main-title">
        Enterprise Policy & Compliance Copilot
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="subtitle">
        Ask questions about approved company policies and receive
        grounded, source-backed answers.
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# Intro panel and clickable example questions
# ============================================================

if not st.session_state.messages:

    st.info(
        "This assistant searches approved enterprise policies "
        "using Azure AI Search and generates grounded answers "
        "with GPT-5.1."
    )

    st.markdown("### Example questions")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("**🌍 Remote Work**")

        if st.button(
            "Can I work from another country for a few weeks?",
            key="example_remote_work",
            use_container_width=True,
        ):
            st.session_state.example_question = (
                "Can I work from another country for a few weeks?"
            )

    with col2:
        st.markdown("**🏖️ Annual Leave**")

        if st.button(
            "How much notice should I give for extended leave?",
            key="example_annual_leave",
            use_container_width=True,
        ):
            st.session_state.example_question = (
                "How much notice should I give for extended leave?"
            )

    with col3:
        st.markdown("**🔐 Information Security**")

        if st.button(
            "What should I do if I suspect a security incident?",
            key="example_security",
            use_container_width=True,
        ):
            st.session_state.example_question = (
                "What should I do if I suspect a security incident?"
            )


# ============================================================
# Display conversation history
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(
            message["content"]
        )

        if (
            message["role"] == "assistant"
            and message.get("sources")
        ):
            display_sources(
                message["sources"]
            )

        if (
            message["role"] == "assistant"
            and message.get("response_time") is not None
        ):
            st.caption(
                f"Response time: "
                f"{message['response_time']:.2f} seconds"
            )


# ============================================================
# Chat input
# ============================================================

typed_question = st.chat_input(
    "Ask a question about company policy..."
)

question = None

if st.session_state.example_question:
    question = st.session_state.example_question
    st.session_state.example_question = None

elif typed_question:
    question = typed_question


# ============================================================
# Process question
# ============================================================

if question:

    question = question.strip()

    if question:

        # ----------------------------------------------------
        # Store user message
        # ----------------------------------------------------

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question,
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        # ----------------------------------------------------
        # Generate grounded answer
        # ----------------------------------------------------

        with st.chat_message("assistant"):

            start_time = time.perf_counter()

            st.session_state.last_query_status = "Processing"

            with st.spinner(
                "Searching policies and generating "
                "a grounded answer..."
            ):

                try:

                    result = answer_policy_question(
                        question=question,
                        top_k=3,
                    )

                    response_time = (
                        time.perf_counter()
                        - start_time
                    )

                    answer = result.get(
                        "answer",
                        "No answer was returned.",
                    )

                    sources = result.get(
                        "sources",
                        [],
                    )

                    # ----------------------------------------
                    # Update system metrics
                    # ----------------------------------------

                    st.session_state.last_response_time = (
                        response_time
                    )

                    st.session_state.last_source_count = (
                        len(sources)
                    )

                    st.session_state.last_query_status = (
                        "Success"
                    )

                    # ----------------------------------------
                    # Display answer
                    # ----------------------------------------

                    st.markdown(answer)

                    display_sources(sources)

                    st.caption(
                        f"Response time: "
                        f"{response_time:.2f} seconds"
                    )

                    # ----------------------------------------
                    # Save assistant response
                    # ----------------------------------------

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": answer,
                            "sources": sources,
                            "response_time": response_time,
                        }
                    )

                    st.session_state.last_sources = sources

                except Exception as exc:

                    response_time = (
                        time.perf_counter()
                        - start_time
                    )

                    # ----------------------------------------
                    # Update failure metrics
                    # ----------------------------------------

                    st.session_state.last_response_time = (
                        response_time
                    )

                    st.session_state.last_source_count = 0

                    st.session_state.last_query_status = (
                        "Error"
                    )

                    # ----------------------------------------
                    # Display error
                    # ----------------------------------------

                    st.error(
                        "The Policy Copilot encountered an "
                        "error while processing your request."
                    )

                    st.caption(
                        f"Failed after "
                        f"{response_time:.2f} seconds"
                    )

                    with st.expander(
                        "Technical details"
                    ):
                        st.code(
                            str(exc)
                        )


# ============================================================
# Footer
# ============================================================

st.markdown(
    """
    <div class="footer">

    <strong>
        Enterprise Policy & Compliance Copilot
    </strong>

    <br><br>

    Built with Microsoft Azure AI technologies.

    <br><br>

    Answers are generated from the indexed policy knowledge
    base and should be verified against official company
    documentation for critical decisions.

    </div>
    """,
    unsafe_allow_html=True,
)