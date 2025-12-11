import pandas as pd
from rapidfuzz import process, fuzz

print("⏳ Loading datasets...")
# Load the files you just created
df_a = pd.read_csv('source_a_clean.csv')
df_b = pd.read_csv('source_b_messy.csv')

results = []

print("🔍 Scanning for duplicates using Fuzzy Logic...")

# Loop through the "Messy" list (Source B)
for index, row_b in df_b.iterrows():
    
    # BLOCKING STRATEGY: 
    # Only compare properties with similar prices (+/- 2000).
    # This makes the script run 100x faster.
    candidates = df_a[
        (df_a['price_estimate'] >= row_b['price_estimate'] - 2000) & 
        (df_a['price_estimate'] <= row_b['price_estimate'] + 2000)
    ]
    
    if candidates.empty:
        continue
        
    # FUZZY MATCHING:
    # Find the best name match in the filtered candidates
    best_match = process.extractOne(
        row_b['full_name'], 
        candidates['full_name'], 
        scorer=fuzz.token_sort_ratio
    )
    
    # ExtractOne returns a tuple: (Matched String, Score, Index)
    if best_match:
        match_name, score, match_index = best_match
        
        # THRESHOLD: If match is stronger than 80%, we keep it
        if score > 80:
            matched_row_a = candidates.loc[match_index]
            results.append({
                'ID_from_B': row_b['record_id'],
                'Name_in_B': row_b['full_name'],
                'Matched_ID_A': matched_row_a['record_id'],
                'Name_in_A': matched_row_a['full_name'],
                'Confidence_Score': score
            })

# Save results
df_results = pd.DataFrame(results)
df_results.to_csv('final_matches.csv', index=False)

print(f"✅ ANALYSIS COMPLETE.")
print(f"   - Found {len(df_results)} duplicates.")
print(f"   - Saved results to 'final_matches.csv'")