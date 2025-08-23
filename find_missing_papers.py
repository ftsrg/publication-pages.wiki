#!/usr/bin/env python3
import json
import re

def extract_titles_from_markdown():
    """Extract all paper titles from the current comprehensive markdown file"""
    with open('Comprehensive-list-of-publications.md', 'r') as f:
        content = f.read()
    
    # Find all paper titles in markdown format: **[Title](URL)**
    pattern = r'\*\*\[([^\]]+)\]\([^)]+\)\*\*'
    titles_in_markdown = re.findall(pattern, content)
    
    return set(titles_in_markdown)

def get_all_titles_from_json():
    """Get all paper titles from the JSON data"""
    with open('publications_data.json', 'r') as f:
        publications = json.load(f)
    
    titles_in_json = []
    for pub in publications:
        titles_in_json.append(pub['title'])
    
    return titles_in_json

def find_missing_papers():
    """Find papers that are in JSON but not in the markdown file"""
    markdown_titles = extract_titles_from_markdown()
    json_titles = get_all_titles_from_json()
    
    print(f"Papers in markdown: {len(markdown_titles)}")
    print(f"Papers in JSON: {len(json_titles)}")
    
    missing_papers = []
    for title in json_titles:
        if title not in markdown_titles:
            missing_papers.append(title)
    
    print(f"Missing papers: {len(missing_papers)}")
    
    return missing_papers, json_titles

def create_missing_papers_file():
    """Create a markdown file with the missing papers"""
    missing_papers, all_json_titles = find_missing_papers()
    
    # Get full details for missing papers
    with open('publications_data.json', 'r') as f:
        publications = json.load(f)
    
    missing_details = []
    for pub in publications:
        if pub['title'] in missing_papers:
            missing_details.append(pub)
    
    # Create markdown content
    markdown_content = f"""# Missing Papers from Comprehensive List

This document lists the {len(missing_papers)} papers that were found in the BME FTSRG bibliography JSON data but are missing from the current comprehensive publication list.

**Total Papers in JSON Data:** {len(all_json_titles)}  
**Papers in Current List:** {len(all_json_titles) - len(missing_papers)}  
**Missing Papers:** {len(missing_papers)}

---

"""
    
    # Group missing papers by year
    from collections import defaultdict
    missing_by_year = defaultdict(list)
    
    for paper in missing_details:
        year = paper.get('year', 'Unknown')
        missing_by_year[year].append(paper)
    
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
            
            markdown_content += f"{i}. **{title}**\n"
            markdown_content += f"   - Authors: {authors}\n"
            markdown_content += f"   - Year: {year}\n"
            markdown_content += f"   - Detail URL: {detail_url}\n"
            
            # Check if PDF is available
            clean_filename = paper.get('clean_filename', '')
            if clean_filename:
                pdf_path = f"pdfs/{clean_filename}.pdf"
                markdown_content += f"   - Expected PDF: {pdf_path}\n"
            
            markdown_content += "\n"
    
    markdown_content += """---

## Next Steps

1. **Add to Comprehensive List**: These papers should be added to the main comprehensive publication list
2. **Find Academic URLs**: Search for proper academic publisher URLs for each paper
3. **Verify PDF Availability**: Check if PDFs exist in the pdfs/ folder and add links accordingly
4. **Update Totals**: Update the final counts in the comprehensive list

---

**Generated:** August 2025  
**Purpose:** Identify missing papers for complete BME FTSRG publication coverage
"""
    
    # Write to file
    with open('Missing-Papers.md', 'w') as f:
        f.write(markdown_content)
    
    print(f"Created Missing-Papers.md with {len(missing_papers)} missing papers")
    
    # Also print the missing titles for immediate reference
    print("\nMissing paper titles:")
    for i, title in enumerate(missing_papers, 1):
        print(f"{i:2d}. {title}")

if __name__ == "__main__":
    create_missing_papers_file()