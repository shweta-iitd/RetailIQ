import streamlit as st

from llm import generate_sql
from sql_executor import execute_query
from visualization import create_chart


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="RetailIQ",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("📊 RetailIQ")

st.subheader(
    "AI-Powered Retail Sales Analytics Assistant"
)

st.write(
    "Ask questions about your retail sales data "
    "in natural language."
)


# --------------------------------------------------
# Example questions
# --------------------------------------------------

st.markdown("### Try asking")

st.write(
    """
    • Which are the top 5 products by revenue?

    • Which country generated the highest revenue?

    • What are the top 10 products by quantity sold?

    • What is the total revenue?

    • Which products have the highest average unit price?
    """
)


# --------------------------------------------------
# User input
# --------------------------------------------------

question = st.text_input(
    "Ask a question about your retail data:",
    placeholder="e.g. Which are the top 5 products by revenue?"
)


# --------------------------------------------------
# Analyze button
# --------------------------------------------------

if st.button("Analyze", type="primary"):

    if not question.strip():

        st.warning(
            "Please enter a question first."
        )

    else:

        try:

            # Generate SQL
            with st.spinner("Generating SQL..."):

                sql = generate_sql(question)


            # Display SQL
            st.markdown("### Generated SQL")

            st.code(
                sql,
                language="sql"
            )


            # Execute SQL
            with st.spinner("Querying retail database..."):

                result = execute_query(sql)


            # Display results
            st.markdown("### Results")
            
            st.dataframe(
                result,
                use_container_width=True
            )
            
            # Create visualization
            fig = create_chart(result)
            if fig is not None:
                st.markdown("### Visualization")
                
                st.plotly_chart(
                    fig,
                    use_container_width=True
                )


        except Exception as e:

            st.error(
                f"Something went wrong: {e}"
            )