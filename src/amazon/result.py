

import pandas as pd
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent.parent
consolidation_path = Path(base_path / "output" / "settlement_mastersheet.csv")
validation_path = Path(base_path / "output_validation" / "validation_processed_summary.csv")


class merge_and_save_result:

    def __init__(self, lst: list):
        self.lst = lst
        
    def update_result_and_validation_summary(self):
        combined_df = pd.concat(self.lst, ignore_index= True)
        combined_df.to_csv(consolidation_path)
        result = combined_df.groupby("source_name").agg({
                "marketplace_name" : "count",
                "date_time" : "count",
                "settlement_id" : "count",
                "type" : "count",
                "order_id" : "count",
                "sku" : "count",
                "description" : "count",
                "quantity" : "sum",
                "marketplace" : "count",
                "account_type" : "count",
                "fulfillment" : "count",
                "order_city" : "count",
                "order_state" : "count",
                "order_postal" : "count",
                "tax_collection_model" : "count",
                "product_sales" : "sum",
                "product_sales_tax" : "sum",
                "shipping_credits" : "sum",
                "shipping_credits_tax" : "sum",
                "gift_wrap_credits" : "sum",
                "giftwrap_credits_tax" : "sum",
                "regulatory_fee" : "sum",
                "tax_on_regulatory_fee" : "sum",
                "promotional_rebates" : "sum",
                "promotional_rebates_tax" : "sum",
                "marketplace_withheld_tax" : "sum",
                "selling_fees" : "sum",
                "fba_fees" : "sum",
                "other_transaction_fees" : "sum",
                "other" : "sum",
                "total" : "sum"
        })

        result['Remark'] = 'processed' 
        result.to_csv(validation_path)

