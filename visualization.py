import pandas as pd
import plotly.express as px


def create_chart(df):

    # Need at least two columns for a chart
    if df.shape[1] < 2:
        return None

    # Make a copy so we don't modify the original result
    data = df.copy()

    # --------------------------------------------------
    # Treat IDs as categorical variables
    # --------------------------------------------------

    id_columns = [
        "product_id",
        "customer_id",
        "invoice_no"
    ]

    for column in id_columns:
        if column in data.columns:
            data[column] = data[column].astype(str)

    # --------------------------------------------------
    # Identify columns
    # --------------------------------------------------

    numeric_columns = data.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = data.select_dtypes(
        exclude="number"
    ).columns.tolist()

    # --------------------------------------------------
    # Prefer product_name over product_id
    # --------------------------------------------------

    if "product_name" in data.columns and numeric_columns:

        y_column = numeric_columns[0]

        fig = px.bar(
            data,
            x="product_name",
            y=y_column,
            title=f"{y_column.replace('_', ' ').title()} by Product"
        )

        fig.update_layout(
            xaxis_title="Product",
            yaxis_title=y_column.replace("_", " ").title(),
            xaxis_tickangle=-45
        )

        return fig

    # --------------------------------------------------
    # Categorical + numeric → bar chart
    # --------------------------------------------------

    if categorical_columns and numeric_columns:

        x_column = categorical_columns[0]
        y_column = numeric_columns[0]

        fig = px.bar(
            data,
            x=x_column,
            y=y_column,
            title=(
                f"{y_column.replace('_', ' ').title()} "
                f"by {x_column.replace('_', ' ').title()}"
            )
        )

        fig.update_layout(
            xaxis_title=x_column.replace("_", " ").title(),
            yaxis_title=y_column.replace("_", " ").title(),
            xaxis_tickangle=-45
        )

        return fig

    # --------------------------------------------------
    # Two numeric columns → scatter plot
    # --------------------------------------------------

    if len(numeric_columns) >= 2:

        x_column = numeric_columns[0]
        y_column = numeric_columns[1]

        fig = px.scatter(
            data,
            x=x_column,
            y=y_column,
            title=(
                f"{y_column.replace('_', ' ').title()} "
                f"vs {x_column.replace('_', ' ').title()}"
            )
        )

        fig.update_layout(
            xaxis_title=x_column.replace("_", " ").title(),
            yaxis_title=y_column.replace("_", " ").title()
        )

        return fig

    return None