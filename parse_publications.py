#!/usr/bin/env python3
import re
import html
from collections import defaultdict

# Dictionary to store publications by year
publications_by_year = defaultdict(list)

# Process all pages
for page_num in range(1, 9):
    filename = f"bibliography_page{page_num}.html"
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Find all biblio entries
        entries = re.findall(r'<div class="biblio-entry">.*?</div></div></span>', content, re.DOTALL)
        
        for entry in entries:
            # Extract title
            title_match = re.search(r'<span class="biblio-title-vancouver"><a[^>]*>([^<]+)</a></span>', entry)
            if not title_match:
                continue
            title = html.unescape(title_match.group(1))
            
            # Extract authors
            author_match = re.search(r'<span class="biblio-authors">(.*?)</span>', entry)
            if author_match:
                authors_html = author_match.group(1)
                # Clean up author names by extracting just the text content
                authors = re.sub(r'<[^>]+>', '', authors_html).strip().rstrip('.')
                authors = html.unescape(authors)
            else:
                authors = ""
            
            # Extract year
            year_match = re.search(r'rft\.date=(\d{4})', entry)
            if year_match:
                year = year_match.group(1)
            else:
                # Try to find year in the text
                year_match2 = re.search(r'(\d{4});', entry)
                if year_match2:
                    year = year_match2.group(1)
                else:
                    year = "Unknown"
            
            # Extract DOI if available
            doi_match = re.search(r'rft_id=info%3Adoi%2F([^&"]+)', entry)
            doi = doi_match.group(1).replace('%2F', '/').replace('%3A', ':') if doi_match else None
            
            # Extract journal/venue information
            venue_match = re.search(r'rft\.title=([^&"]+)', entry)
            if venue_match:
                venue = html.unescape(venue_match.group(1).replace('+', ' ').replace('%7B%26amp%3B%7D', '&').replace('%2C', ','))
            else:
                # Try to extract from the visible text after title
                venue_pattern = r'</span>\.\s*([^<]+?)\.\s*\d{4}'
                venue_match2 = re.search(venue_pattern, entry)
                venue = venue_match2.group(1).strip() if venue_match2 else "Unknown"
            
            publications_by_year[year].append({
                'title': title,
                'authors': authors,
                'venue': venue,
                'doi': doi,
                'year': year
            })
            
    except FileNotFoundError:
        print(f"File {filename} not found")
        
# Print results organized by year (newest first)
years = sorted(publications_by_year.keys(), reverse=True)

print("# Publications Summary")
print(f"Total publications found: {sum(len(pubs) for pubs in publications_by_year.values())}")
print()

for year in years:
    if year != "Unknown":
        print(f"## {year} ({len(publications_by_year[year])} publications)")
        for pub in publications_by_year[year]:
            print(f"- **{pub['title']}** - {pub['authors']}")
            if pub['doi']:
                print(f"  DOI: {pub['doi']}")
            print()

# Save to JSON for further processing
import json
with open('publications_data.json', 'w', encoding='utf-8') as f:
    json.dump(dict(publications_by_year), f, indent=2, ensure_ascii=False)

print("Data saved to publications_data.json")