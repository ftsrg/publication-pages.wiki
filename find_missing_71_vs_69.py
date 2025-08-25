#!/usr/bin/env python3
import json
import re

def normalize_title(title):
    """Normalize title for comparison"""
    normalized = re.sub(r'[^\w\s]', '', title.lower())
    normalized = re.sub(r'\s+', ' ', normalized).strip()
    return normalized

def find_missing_2_papers():
    """Find the 2 papers missing from markdown (71 unique vs 69 in markdown)"""
    
    # Load JSON data
    with open('publications_data.json', 'r') as f:
        data = json.load(f)
    
    # Create unique papers list considering metadata
    unique_papers = {}
    for pub in data:
        # Create unique key with title, year, and authors
        authors_str = ', '.join(sorted(pub.get('authors', [])))
        key = f"{pub['title']}|{pub.get('year', 'Unknown')}|{authors_str}"
        
        if key not in unique_papers:
            unique_papers[key] = pub
    
    print(f"Unique papers in JSON (considering metadata): {len(unique_papers)}")
    
    # Get papers from markdown
    with open('Comprehensive-list-of-publications.md', 'r') as f:
        content = f.read()
    
    # Extract titles from markdown
    pattern = r'\*\*\[([^\]]+)\]\([^)]+\)\*\*'
    markdown_titles = re.findall(pattern, content)
    markdown_normalized = set(normalize_title(t) for t in markdown_titles)
    
    print(f"Papers in markdown: {len(markdown_titles)}")
    
    # Find papers in JSON but not in markdown
    missing = []
    found = []
    
    for key, pub in unique_papers.items():
        title_norm = normalize_title(pub['title'])
        
        # Check if this normalized title exists in markdown
        if title_norm in markdown_normalized:
            found.append(pub)
        else:
            # Could be missing
            missing.append(pub)
    
    # The "Static Type Checking" papers need special handling
    static_type_papers = [p for p in unique_papers.values() 
                          if 'Static Type Checking of Model Transformation Programs' in p['title']]
    
    print(f"\n'Static Type Checking of Model Transformation Programs' versions in JSON:")
    for p in static_type_papers:
        authors = ', '.join(p.get('authors', []))
        print(f"  - Year: {p.get('year')}, Authors: {authors}")
    
    # Check what's in markdown for Static Type Checking
    static_in_markdown = [t for t in markdown_titles if 'Static Type Checking' in t]
    print(f"\n'Static Type Checking' papers in markdown:")
    for t in static_in_markdown:
        print(f"  - {t}")
    
    # Manual check for the actual missing papers
    print(f"\n" + "="*80)
    print("POTENTIALLY MISSING PAPERS")
    print("="*80)
    
    # Since we have 71 unique in JSON and 69 in markdown, we need to find the 2 missing
    # Let's be more precise by checking exact title+year+author combinations
    
    json_papers_full = []
    for pub in data:
        authors = ', '.join(pub.get('authors', []))
        json_papers_full.append({
            'title': pub['title'],
            'year': pub.get('year', 'Unknown'),
            'authors': authors,
            'normalized': normalize_title(pub['title'])
        })
    
    # Count unique combinations
    unique_combinations = set()
    for p in json_papers_full:
        combo = f"{p['title']}|{p['year']}|{p['authors']}"
        unique_combinations.add(combo)
    
    print(f"\nUnique title+year+author combinations in JSON: {len(unique_combinations)}")
    
    # The 2 missing papers are likely:
    # 1. One version of "Static Type Checking of Model Transformation Programs" with 3 authors
    # 2. Another paper we haven't identified yet
    
    # Let's find papers that appear in JSON but might not be in markdown
    print(f"\nSearching for the 2 missing papers...")
    
    # Group JSON papers by normalized title
    from collections import defaultdict
    json_by_norm_title = defaultdict(list)
    for pub in data:
        norm = normalize_title(pub['title'])
        json_by_norm_title[norm].append(pub)
    
    # Check each group
    for norm_title, papers in json_by_norm_title.items():
        if len(papers) > 1:
            # Multiple versions of same title
            unique_versions = {}
            for p in papers:
                authors = ', '.join(p.get('authors', []))
                key = f"{p.get('year')}|{authors}"
                if key not in unique_versions:
                    unique_versions[key] = p
            
            if len(unique_versions) > 1:
                print(f"\nTitle with multiple unique versions: '{papers[0]['title']}'")
                for key, p in unique_versions.items():
                    year, authors = key.split('|', 1)
                    print(f"  - Year: {year}, Authors: {authors}")

if __name__ == "__main__":
    find_missing_2_papers()