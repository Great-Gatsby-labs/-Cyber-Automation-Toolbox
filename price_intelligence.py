#!/usr/bin/env python3

# DATA-DRIVEN ARCHITECTURE (Replacing a 50-line manual elif ladder)
# A clean dictionary structure mapping master product categories to variant aliases
product_catalog = {
    "PS5 Pro": ["PlayStation 5 Pro Console", "Sony PS5-P", "PS5-Pro-White"],
    "Xbox Series X": ["Xbox SX", "Microsoft Xbox Series X 1TB", "XBSX-Console"],
    "Switch 2": ["Nintendo Switch 2", "N-Switch-v2", "Switch-2-Base"]
}

def log_market_data(product_name, discovered_price):
    """
    Appends the bot's findings straight to a local audit log.
    Uses 'with open' as an automated memory safeguard to close the file safely after writing.
    """
    with open("competitor_prices.txt", "a") as file:
        # \n triggers a universal newline execution so entry 2 doesn't overwrite entry 1
        file.write(f"Product: {product_name} | Price Captured: £{discovered_price} | Log Status: Verified\n")
    print(f"[+] Transaction saved to audit document.")

def run_price_sweep(master_product):
    """
    Loops through variant catalogs to locate product matches on competitor platforms.
    """
    # Dynamically extract the specific list of alternative names from our dictionary table
    alternative_names = product_catalog[master_product]
    
    for alias in alternative_names:
        print(f"[*] Querying third-party database for naming alias: '{alias}'")
        
        # ELIF MULTI-STEP LOGIC LADDER
        if alias == "Sony PS5-P":
            # (Simulation: Bot matches short-hand string, records price, and breaks loop)
            log_market_data(master_product, "699.99")
            break
            
        elif alias == "Microsoft Xbox Series X 1TB":
            log_market_data(master_product, "479.99")
            break
            
        else:
            # Fallback path if the specific alias isn't the active target on this loop pass
            print(f"[-] Variant layout mismatch for '{alias}'. Advancing loop structure...")

# Execution test: Triggers the master automation cascade for a target catalog item
print("--- Launching Enterprise Market Audit ---")
run_price_sweep("PS5 Pro")
