#!/usr/bin/env python3
import json
import re

def normalize_title_strict(title):
    """Strictly normalize titles for exact matching"""
    # Convert to lowercase, remove all punctuation and extra spaces
    normalized = re.sub(r'[^\w\s]', '', title.lower())
    normalized = re.sub(r'\s+', ' ', normalized).strip()
    return normalized

def get_json_titles():
    """Get all titles from JSON data"""
    with open('publications_data.json', 'r') as f:
        publications = json.load(f)
    
    json_papers = {}
    for i, pub in enumerate(publications):
        normalized = normalize_title_strict(pub['title'])
        json_papers[normalized] = {
            'index': i,
            'title': pub['title'],
            'authors': pub['authors'],
            'year': pub['year'],
            'detail_url': pub.get('detail_url', ''),
            'clean_filename': pub.get('clean_filename', '')
        }
    
    return json_papers

def get_markdown_titles():
    """Get all titles from markdown file"""
    with open('Comprehensive-list-of-publications.md', 'r') as f:
        content = f.read()
    
    # Find all paper titles in markdown format: **[Title](URL)**
    pattern = r'\*\*\[([^\]]+)\]\([^)]+\)\*\*'
    titles_in_markdown = re.findall(pattern, content)
    
    markdown_titles = set()
    for title in titles_in_markdown:
        normalized = normalize_title_strict(title)
        markdown_titles.add(normalized)
    
    return markdown_titles, titles_in_markdown

def find_missing_papers():
    """Find the exact 6 missing papers"""
    json_papers = get_json_titles()
    markdown_normalized, markdown_original = get_markdown_titles()
    
    print(f"JSON papers: {len(json_papers)}")
    print(f"Markdown papers: {len(markdown_normalized)}")
    print(f"Expected missing: {len(json_papers) - len(markdown_normalized)}")
    
    missing_papers = []
    found_papers = []
    
    for normalized_title, paper_data in json_papers.items():
        if normalized_title in markdown_normalized:
            found_papers.append(paper_data)
        else:
            missing_papers.append(paper_data)
    
    print(f"Actually missing: {len(missing_papers)}")
    print(f"Found papers: {len(found_papers)}")
    
    return missing_papers

def create_missing_report():
    """Create detailed report of missing papers"""
    missing_papers = find_missing_papers()
    
    if not missing_papers:
        print("No missing papers found!")
        return
    
    # Sort by year (newest first)
    missing_papers.sort(key=lambda x: (x['year'], x['title']), reverse=True)
    
    print("\n" + "="*80)
    print(f"MISSING PAPERS REPORT - {len(missing_papers)} papers")
    print("="*80)
    
    for i, paper in enumerate(missing_papers, 1):
        title = paper['title']
        authors = ', '.join(paper['authors']) if paper['authors'] else 'No authors'
        year = paper['year']
        detail_url = paper.get('detail_url', 'N/A')
        clean_filename = paper.get('clean_filename', 'N/A')
        
        print(f"\n{i}. **{title}**")
        print(f"   Authors: {authors}")
        print(f"   Year: {year}")
        print(f"   Detail URL: {detail_url}")
        print(f"   Clean filename: {clean_filename}")
        
        # Check if PDF exists
        import os
        if clean_filename and clean_filename != 'N/A':
            pdf_path = f"pdfs/{clean_filename}.pdf"
            if os.path.exists(pdf_path):
                print(f"   PDF: ✅ Available ({pdf_path})")
            else:
                print(f"   PDF: ❌ Not found ({pdf_path})")
        else:
            print(f"   PDF: ❓ No filename available")
    
    # Create markdown file
    markdown_content = f"""# The 6 Missing Papers

Found {len(missing_papers)} papers in JSON data that are missing from the comprehensive publication list.

**JSON Total:** {len(find_missing_papers()) + 68}  
**Markdown Total:** 68  
**Missing:** {len(missing_papers)}

---

"""
    
    for i, paper in enumerate(missing_papers, 1):
        title = paper['title']
        authors = ', '.join(paper['authors']) if paper['authors'] else 'No authors'
        year = paper['year']
        detail_url = paper.get('detail_url', 'N/A')
        clean_filename = paper.get('clean_filename', '')
        
        markdown_content += f"## {i}. {title} ({year})\n\n"
        markdown_content += f"**Authors:** {authors}  \n"
        markdown_content += f"**Year:** {year}  \n"
        markdown_content += f"**Detail URL:** {detail_url}  \n"
        
        # PDF status
        import os
        if clean_filename:
            pdf_path = f"pdfs/{clean_filename}.pdf"
            if os.path.exists(pdf_path):
                markdown_content += f"**PDF:** ✅ Available (`{pdf_path}`)  \n"
            else:
                markdown_content += f"**PDF:** ❌ Not found (`{pdf_path}`)  \n"
        else:
            markdown_content += f"**PDF:** ❓ No filename available  \n"
        
        markdown_content += "\n"
    
    markdown_content += """---

## Next Steps

1. **Add these papers** to the comprehensive publication list
2. **Find academic URLs** for each paper from publishers
3. **Link PDFs** where available
4. **Update total count** to reflect true 74 papers

---

**Generated:** August 2025  
**Purpose:** Identify the exact 6 missing papers to complete the comprehensive list
"""
    
    with open('The-6-Missing-Papers.md', 'w') as f:
        f.write(markdown_content)
    
    print(f"\n✅ Created 'The-6-Missing-Papers.md' with detailed information")
    
    return missing_papers

if __name__ == "__main__":
    missing = create_missing_report()