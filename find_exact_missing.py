#!/usr/bin/env python3
import json
import re
from collections import defaultdict

def normalize_title(title):
    """Normalize titles for better matching by removing special characters and extra spaces"""
    # Remove special characters and normalize spacing
    normalized = re.sub(r'[^\w\s]', ' ', title.lower())
    normalized = re.sub(r'\s+', ' ', normalized).strip()
    return normalized

def extract_titles_from_markdown():
    """Extract all paper titles from the current comprehensive markdown file"""
    with open('Comprehensive-list-of-publications.md', 'r') as f:
        content = f.read()
    
    # Find all paper titles in markdown format: **[Title](URL)**
    pattern = r'\*\*\[([^\]]+)\]\([^)]+\)\*\*'
    titles_in_markdown = re.findall(pattern, content)
    
    # Normalize titles for comparison
    normalized_titles = {}
    for title in titles_in_markdown:
        normalized = normalize_title(title)
        normalized_titles[normalized] = title
    
    return normalized_titles

def get_all_papers_from_json():
    """Get all papers from JSON with full details"""
    with open('publications_data.json', 'r') as f:
        publications = json.load(f)
    
    papers_by_normalized_title = {}
    for pub in publications:
        normalized = normalize_title(pub['title'])
        papers_by_normalized_title[normalized] = pub
    
    return papers_by_normalized_title

def find_truly_missing_papers():
    """Find papers that are truly missing by doing normalized comparison"""
    markdown_titles = extract_titles_from_markdown()
    json_papers = get_all_papers_from_json()
    
    print(f"Papers in markdown (normalized): {len(markdown_titles)}")
    print(f"Papers in JSON (normalized): {len(json_papers)}")
    
    missing_papers = []
    found_papers = []
    
    for normalized_title, paper_data in json_papers.items():
        if normalized_title in markdown_titles:
            found_papers.append({
                'json_title': paper_data['title'],
                'markdown_title': markdown_titles[normalized_title],
                'year': paper_data['year']
            })
        else:
            missing_papers.append(paper_data)
    
    print(f"Found papers: {len(found_papers)}")
    print(f"Missing papers: {len(missing_papers)}")
    
    return missing_papers, found_papers

def create_exact_missing_list():
    """Create a list of the exact missing papers"""
    missing_papers, found_papers = find_truly_missing_papers()
    
    if not missing_papers:
        print("No missing papers found! All papers from JSON are in the markdown file.")
        return
    
    # Group missing papers by year
    missing_by_year = defaultdict(list)
    for paper in missing_papers:
        year = paper.get('year', 'Unknown')
        missing_by_year[year].append(paper)
    
    # Create markdown content
    markdown_content = f"""# Exact Missing Papers from Comprehensive List

This document lists the {len(missing_papers)} papers that are definitively missing from the comprehensive publication list after normalized title comparison.

**Total Papers in JSON Data:** {len(missing_papers) + len(found_papers)}  
**Papers Successfully Matched in Current List:** {len(found_papers)}  
**Papers Definitely Missing:** {len(missing_papers)}

---

"""
    
    # Sort years in descending order
    sorted_years = sorted([y for y in missing_by_year.keys() if y != 'Unknown'], key=int, reverse=True)
    if 'Unknown' in missing_by_year:
        sorted_years.append('Unknown')
    
    for year in sorted_years:
        papers = missing_by_year[year]
        markdown_content += f"## {year} ({len(papers)} papers)\n\n"
        
        for i, paper in enumerate(papers, 1):
            title = paper['title']
            authors = ', '.join(paper['authors'])
            detail_url = paper.get('detail_url', 'N/A')
            clean_filename = paper.get('clean_filename', '')
            
            markdown_content += f"{i}. **{title}**\n"
            markdown_content += f"   - Authors: {authors}\n"
            markdown_content += f"   - Year: {year}\n"
            markdown_content += f"   - Detail URL: {detail_url}\n"
            
            # Check if PDF exists
            if clean_filename:
                import os
                pdf_path = f"pdfs/{clean_filename}.pdf"
                if os.path.exists(pdf_path):
                    markdown_content += f"   - ✅ PDF Available: {pdf_path}\n"
                else:
                    markdown_content += f"   - ❌ PDF Not Found: {pdf_path}\n"
            else:
                markdown_content += f"   - ❓ No PDF filename available\n"
            
            markdown_content += "\n"
    
    markdown_content += """---

## Next Steps

1. **Add These Papers**: These {count} papers need to be added to the comprehensive publication list
2. **Find Academic URLs**: Search for proper academic publisher URLs for each paper  
3. **Add PDF Links**: Link to available PDFs in the pdfs/ folder
4. **Verify Completeness**: Ensure final list matches the original BME FTSRG bibliography

---

**Generated:** August 2025  
**Purpose:** Identify the exact missing papers for complete BME FTSRG publication coverage
""".format(count=len(missing_papers))
    
    # Write to file
    with open('Exact-Missing-Papers.md', 'w') as f:
        f.write(markdown_content)
    
    print(f"Created Exact-Missing-Papers.md with {len(missing_papers)} missing papers")
    
    # Print summary
    print(f"\nMissing papers by year:")
    for year in sorted_years:
        papers = missing_by_year[year]
        print(f"  {year}: {len(papers)} papers")
    
    # Print first few missing titles
    print(f"\nFirst 10 missing paper titles:")
    for i, paper in enumerate(missing_papers[:10], 1):
        print(f"{i:2d}. {paper['title']} ({paper['year']})")
    
    if len(missing_papers) > 10:
        print(f"    ... and {len(missing_papers) - 10} more")

if __name__ == "__main__":
    create_exact_missing_list()