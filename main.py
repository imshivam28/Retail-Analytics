
# Import functions from project modules

from src.data_cleaning import (
    load_data,
    explore_data,
    clean_data,
    save_clean_data
)

from src.data_analysis import (
    calculate_statistics,
    top_customers,
    monthly_revenue,
    category_analysis,
    country_analysis,
    product_analysis
)

from src.visualization import generate_all_charts

from src.prediction import train_models




def main():

    print("\n====================================")

    print("     RETAIL ANALYTICS PROJECT")

    print("====================================")

  

    print("\nPART 1: DATA CLEANING")

    raw_data = load_data(
        "data/retail_transactions.csv"
    )

    explore_data(raw_data)

    cleaned_data = clean_data(raw_data)

    save_clean_data(
        cleaned_data,
        "data/cleaned_transactions.csv"
    )

    print("\nCleaned dataset preview:")

    print(cleaned_data.head())


    print("\nPART 2: NUMERICAL ANALYSIS")

    calculate_statistics(cleaned_data)

    customers = top_customers(cleaned_data)

    monthly = monthly_revenue(cleaned_data)

    category = category_analysis(cleaned_data)

    country = country_analysis(cleaned_data)

    products = product_analysis(cleaned_data)

    
    print("\nPART 3: DATA VISUALISATION")

    generate_all_charts(
        cleaned_data,
        monthly,
        category,
        customers,
        country
    )


    
    
    print("\nPART 4: SALES PREDICTION")

    predictions = train_models(cleaned_data)

    print("\n========== PREDICTION RESULTS ==========")

    print(predictions)


   

    print("\nPART 5: BUSINESS RECOMMENDATIONS")

    print(
        "\nBest Product Category:",
        category.idxmax()
    )

    print(
        "\nTop Revenue Country:",
        country.idxmax()
    )

    print(
        "\nTop Revenue Product:",
        products.idxmax()
    )

    print(
        "\nTop Customer:",
        customers.index[0]
    )

    print(
        "\nStrongest Sales Month:",
        monthly.idxmax()
    )
    


if __name__ == "__main__":

    main()
