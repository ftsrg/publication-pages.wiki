#!/usr/bin/env python3
import json
import re
from collections import Counter

def normalize_title_strict(title):
    """Strictly normalize titles for exact matching"""
    normalized = re.sub(r'[^\w\s]', '', title.lower())
    normalized = re.sub(r'\s+', ' ', normalized).strip()
    return normalized

def analyze_json_data():
    """Analyze JSON data for duplicates and unique papers"""
    with open('publications_data.json', 'r') as f:
        data = json.load(f)
    
    print(f"Total JSON entries: {len(data)}")
    
    # Find duplicates by exact title match
    titles = [pub['title'] for pub in data]
    title_counts = Counter(titles)
    duplicates = [(title, count) for title, count in title_counts.items() if count > 1]
    
    print(f"Unique titles: {len(set(titles))}")
    print(f"Duplicate titles: {len(duplicates)}")
    print(f"Total duplicate entries: {sum(count - 1 for title, count in duplicates)}")
    
    # Show duplicates
    if duplicates:
        print("\nDuplicate titles:")
        for title, count in sorted(duplicates, key=lambda x: x[1], reverse=True):
            print(f"  {count}x: {title}")
    
    # Create unique papers list
    unique_papers = {}
    for pub in data:
        title = pub['title']
        if title not in unique_papers:
            unique_papers[title] = pub
    
    print(f"\nUnique papers after deduplication: {len(unique_papers)}")
    return unique_papers

def get_markdown_titles():
    """Get all titles from markdown file"""
    with open('Comprehensive-list-of-publications.md', 'r') as f:
        content = f.read()
    
    pattern = r'\*\*\[([^\]]+)\]\([^)]+\)\*\*'
    titles_in_markdown = re.findall(pattern, content)
    
    print(f"Titles in markdown: {len(titles_in_markdown)}")
    return set(normalize_title_strict(title) for title in titles_in_markdown)

def find_actual_missing():
    """Find what's actually missing after deduplication"""
    unique_json_papers = analyze_json_data()
    markdown_titles_normalized = get_markdown_titles()
    
    # Compare normalized titles
    missing = []
    found = []
    
    for title, paper_data in unique_json_papers.items():
        normalized = normalize_title_strict(title)
        if normalized in markdown_titles_normalized:
            found.append(paper_data)
        else:
            missing.append(paper_data)
    
    print(f"\n" + "="*60)
    print(f"FINAL COMPARISON AFTER DEDUPLICATION")
    print("="*60)
    print(f"Unique JSON papers: {len(unique_json_papers)}")
    print(f"Papers found in markdown: {len(found)}")
    print(f"Papers actually missing: {len(missing)}")
    
    if missing:
        print(f"\nMissing papers:")
        for i, paper in enumerate(missing, 1):
            print(f"{i}. {paper['title']} ({paper['year']})")
            authors = ', '.join(paper['authors']) if paper['authors'] else 'No authors'
            print(f"   Authors: {authors}")
            print()
    else:
        print("\nNo papers are actually missing after accounting for duplicates!")
    
    return missing, unique_json_papers

def create_deduplication_report():
    """Create a comprehensive deduplication report"""
    missing, unique_papers = find_actual_missing()
    
    # Create markdown report
    markdown_content = f"""# JSON Data Analysis: Duplicates and Missing Papers

## Summary

**Original JSON entries:** 84  
**Unique papers (after deduplication):** {len(unique_papers)}  
**Papers in comprehensive markdown:** 68  
**Actually missing papers:** {len(missing)}

## Duplicate Analysis

The JSON data contains multiple entries for the same papers, likely due to:
- Processing multiple bibliography pages
- Different metadata extraction
- Slight variations in title formatting

### Duplicates Found:
"""
    
    # Get duplicate info
    with open('publications_data.json', 'r') as f:
        data = json.load(f)
    
    titles = [pub['title'] for pub in data]
    title_counts = Counter(titles)
    duplicates = [(title, count) for title, count in title_counts.items() if count > 1]
    
    for title, count in sorted(duplicates, key=lambda x: x[1], reverse=True):
        markdown_content += f"- **{count}x duplicates:** {title}\n"
    
    markdown_content += f"\n**Total duplicate entries:** {sum(count - 1 for title, count in duplicates)}\n\n"
    
    if missing:
        markdown_content += "## Missing Papers\n\n"
        for i, paper in enumerate(missing, 1):
            title = paper['title']
            authors = ', '.join(paper['authors']) if paper['authors'] else 'No authors'
            year = paper['year']
            
            markdown_content += f"### {i}. {title} ({year})\n\n"
            markdown_content += f"**Authors:** {authors}  \n"
            markdown_content += f"**Year:** {year}  \n"
            
            # Check PDF
            clean_filename = paper.get('clean_filename', '')
            if clean_filename:
                import os
                pdf_path = f"pdfs/{clean_filename}.pdf"
                if os.path.exists(pdf_path):
                    markdown_content += f"**PDF:** ✅ Available (`{pdf_path}`)  \n"
                else:
                    markdown_content += f"**PDF:** ❌ Not found (`{pdf_path}`)  \n"
            else:
                markdown_content += f"**PDF:** ❓ No filename available  \n"
            
            markdown_content += "\n"
    else:
        markdown_content += "## Result\n\n✅ **No papers are actually missing!** The comprehensive markdown file contains all unique papers from the JSON data.\n\n"
    
    markdown_content += """---

## Conclusion

The discrepancy between 84 JSON entries and 68 markdown papers is explained by:
1. **15 duplicate entries** in the JSON data from processing multiple sources
2. **After deduplication:** 69 unique papers in JSON
3. **Current comprehensive list:** 68 papers
4. **Actual missing:** """ + str(len(missing)) + """ papers

The comprehensive publication list is """ + ("complete" if not missing else f"missing {len(missing)} paper(s)") + """ after accounting for duplicates.

---

**Generated:** August 2025  
**Purpose:** Analyze JSON duplicates and find truly missing papers
"""
    
    with open('JSON-Deduplication-Analysis.md', 'w') as f:
        f.write(markdown_content)
    
    print(f"✅ Created 'JSON-Deduplication-Analysis.md'")
    return missing

if __name__ == "__main__":
    missing = create_deduplication_report()