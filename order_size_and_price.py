import main
import pandas as pd

'''
IMPORTANT: Run the scanner first and make sure everything is working correctly.
This tool is intended only as an additional aid.
'''


if len(main.filtered_summaries) == 0:
    print("No candidates found today.")

elif not len(main.filtered_summaries) == 0:
    account_balance= float(input("Account balance: "))
    allocation_percentage= float(input("Percentage of the account allocated to the strategy: "))

    order_details_table= pd.DataFrame( 
    columns=["Company","Limit Order Price","Limit Order Size"]
    )
    candidate_table= main.candidate_table.reset_index()
    num_candidates= list(range(len(main.filtered_summaries)))

    for number in num_candidates:
        limit_order_price= candidate_table["Latest Close"].iloc[number] * 0.97
        limit_order_size= account_balance*((allocation_percentage / 100) / 5) / limit_order_price #5 because each position is allocated 20% of the account balance.

        order_details_table.loc[len(order_details_table)]= [candidate_table["Company"].iloc[number], limit_order_price, limit_order_size]

    order_details_table= order_details_table.set_index("Company")
    print(f"\n\n{order_details_table[:5]}")