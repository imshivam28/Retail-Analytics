
import matplotlib.pyplot as plt
import os
import pandas as pd
import plotly.graph_objects as go


def create_output_folder():

    os.makedirs(
        "outputs",
        exist_ok=True
    )


def monthly_chart(monthly):

    plt.figure(figsize=(10, 5))

    plt.plot(
        monthly.index.astype(str),
        monthly.values,
        marker="o"
    )

    plt.title("Monthly Revenue Evolution")
    plt.xlabel("Month")
    plt.ylabel("Revenue")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("outputs/monthly_revenue.png")

    plt.close()


def category_chart(category):

    plt.figure(figsize=(9, 5))

    category.plot(kind="bar")

    plt.title("Revenue by Product Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("outputs/category_revenue.png")

    plt.close()


def customer_chart(customers):

    plt.figure(figsize=(10, 5))

    customers.sort_values().plot(
        kind="barh"
    )

    plt.title("Top 10 Customers")
    plt.xlabel("Total Spending")
    plt.ylabel("Customer ID")

    plt.tight_layout()

    plt.savefig("outputs/customer_analysis.png")

    plt.close()


def revenue_histogram(df):

    plt.figure(figsize=(9, 5))

    plt.hist(
        df["total_revenue"],
        bins=30,
        edgecolor="black"
    )

    plt.title("Revenue Distribution")
    plt.xlabel("Revenue")
    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig("outputs/revenue_distribution.png")

    plt.close()


def quantity_scatter(df):

    plt.figure(figsize=(9, 5))

    plt.scatter(
        df["quantity"],
        df["total_revenue"],
        alpha=0.6
    )

    plt.title("Quantity vs Revenue")
    plt.xlabel("Quantity")
    plt.ylabel("Revenue")

    plt.tight_layout()

    plt.savefig("outputs/quantity_vs_revenue.png")

    plt.close()
    

def monthly_interactive_chart(monthly):

   
    fig = go.Figure()

    
    fig.add_trace(
        go.Scatter(
            y=monthly.index.to_timestamp(),
            x=monthly.values,
        

            mode="lines+markers",

            name="Monthly Revenue",

            
            hovertemplate=
                "<b>Month:</b> %{x|%b-%Y}<br>" +
                "<b>Revenue:</b> ₹%{y:,.2f}" +
                "<extra></extra>"
        )
    )
    

    
    fig.update_layout(

        title="Monthly Revenue Evolution",

        xaxis_title="Month",

        yaxis_title="Revenue",

        template="plotly_white",

        hovermode="x unified",

        width=1100,

        height=550
    )

    
    fig.update_xaxes(
        tickformat="%b-%Y",
        tickangle=-45
    )

  
    fig.update_yaxes(
        tickformat=",.2f"
    )

    
    fig.write_html(
        "outputs/monthly_revenue.html",
        include_plotlyjs=True
    )

    print("Interactive HTML chart generated successfully!")
    
    
    
    
def country_chart(country):

    plt.figure(figsize=(10, 5))

    country.plot(kind="bar")

    plt.title("Revenue by Country")
    plt.xlabel("Country")
    plt.ylabel("Revenue")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("outputs/country_revenue.png")

    plt.close()
    

def category_heatmap(df):

    import pandas as pd
    import matplotlib.pyplot as plt
    import os

    
    os.makedirs("outputs", exist_ok=True)


    data = df.copy()

  
    data["order_date"] = pd.to_datetime(data["order_date"])

   
    data["revenue"] = data["quantity"] * data["unit_price"]

    
    data["month"] = data["order_date"].dt.to_period("M")

    heatmap_data = data.pivot_table(
        index="category",
        columns="month",
        values="revenue",
        aggfunc="sum",
        fill_value=0
    )

    
    heatmap_data = heatmap_data.sort_index(axis=1)

    
    fig, ax = plt.subplots(figsize=(15, 7))

    image = ax.imshow(
        heatmap_data.values,
        cmap="YlOrRd",
        aspect="auto",
        interpolation="nearest"
    )

  
    ax.set_yticks(range(len(heatmap_data.index)))
    ax.set_yticklabels(heatmap_data.index, fontsize=10)

   
    month_labels = [
        month.strftime("%b-%Y")
        for month in heatmap_data.columns
    ]

    interval = 1 if len(month_labels) <= 18 else 2

    tick_positions = list(range(0, len(month_labels), interval))

    ax.set_xticks(tick_positions)
    ax.set_xticklabels(
        [month_labels[i] for i in tick_positions],
        rotation=45,
        ha="right",
        fontsize=9
    )

    ax.set_title(
        "Category-wise Monthly Revenue Heatmap",
        fontsize=16,
        fontweight="bold",
        pad=15
    )

    ax.set_xlabel("Month", fontsize=12)
    ax.set_ylabel("Product Category", fontsize=12)

    colorbar = fig.colorbar(image, ax=ax)
    colorbar.set_label("Total Revenue (₹)", fontsize=11)

  
    ax.tick_params(axis="both", length=0)
    ax.grid(False)

   
    plt.tight_layout()

  
    plt.savefig(
        "outputs/category_heatmap.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("Category heatmap generated successfully!")



def generate_all_charts(
    df,
    monthly,
    category,
    customers,
    country,
    
):

    create_output_folder()
    
    monthly_interactive_chart(monthly)

    monthly_chart(monthly)

    category_chart(category)

    customer_chart(customers)

    revenue_histogram(df)

    quantity_scatter(df)

    country_chart(country)
    
    category_heatmap(df)

    print("\nAll charts generated successfully!")
