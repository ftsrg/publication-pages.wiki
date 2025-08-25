#!/usr/bin/env python3
import json
from collections import defaultdict

def analyze_duplicates_with_metadata():
    """Analyze duplicates considering all metadata"""
    with open('publications_data.json', 'r') as f:
        data = json.load(f)
    
    print(f"Total JSON entries: {len(data)}")
    
    # Group by title to find potential duplicates
    papers_by_title = defaultdict(list)
    for i, pub in enumerate(data):
        papers_by_title[pub['title']].append({
            'index': i,
            'title': pub['title'],
            'authors': pub.get('authors', []),
            'year': pub.get('year', 'Unknown'),
            'detail_url': pub.get('detail_url', ''),
            'clean_filename': pub.get('clean_filename', '')
        })
    
    # Find titles with multiple entries
    potential_duplicates = {title: papers for title, papers in papers_by_title.items() if len(papers) > 1}
    
    print(f"Titles appearing multiple times: {len(potential_duplicates)}")
    
    true_duplicates = []
    different_papers = []
    
    for title, papers in potential_duplicates.items():
        # Check if papers have different years or significantly different metadata
        years = set(p['year'] for p in papers)
        author_sets = [set(p['authors']) for p in papers]
        urls = set(p['detail_url'] for p in papers)
        
        # Check if all have same year and authors
        same_year = len(years) == 1
        same_authors = all(author_sets[0] == a for a in author_sets[1:]) if author_sets else True
        
        if same_year and same_authors:
            true_duplicates.append((title, papers))
        else:
            different_papers.append((title, papers))
    
    print(f"\nTrue duplicates (same title, year, authors): {len(true_duplicates)}")
    print(f"Different papers (same title, different metadata): {len(different_papers)}")
    
    # Show different papers with same title
    if different_papers:
        print("\n" + "="*80)
        print("DIFFERENT PAPERS WITH SAME TITLE")
        print("="*80)
        for title, papers in different_papers:
            print(f"\nTitle: '{title}'")
            print(f"Number of entries: {len(papers)}")
            for i, p in enumerate(papers, 1):
                print(f"\n  Version {i}:")
                print(f"    Year: {p['year']}")
                print(f"    Authors: {', '.join(p['authors']) if p['authors'] else 'No authors'}")
                print(f"    URL: {p['detail_url'][:80] if p['detail_url'] else 'No URL'}")
    
    # Show true duplicates
    if true_duplicates:
        print("\n" + "="*80)
        print("TRUE DUPLICATES (can be safely merged)")
        print("="*80)
        for title, papers in true_duplicates:
            years = set(p['year'] for p in papers)
            print(f"\n'{title}' ({list(years)[0]})")
            print(f"  - {len(papers)} identical entries")
    
    return true_duplicates, different_papers

def count_unique_papers():
    """Count truly unique papers considering all metadata"""
    with open('publications_data.json', 'r') as f:
        data = json.load(f)
    
    true_duplicates, different_papers = analyze_duplicates_with_metadata()
    
    # Calculate unique papers
    # Start with all papers
    unique_count = len(data)
    
    # Subtract duplicate entries for true duplicates
    for title, papers in true_duplicates:
        unique_count -= (len(papers) - 1)  # Keep one, remove duplicates
    
    # Different papers with same title are all unique
    # (no subtraction needed)
    
    print(f"\n" + "="*80)
    print("FINAL COUNT")
    print("="*80)
    print(f"Total JSON entries: {len(data)}")
    print(f"True duplicate entries to remove: {sum(len(papers) - 1 for title, papers in true_duplicates)}")
    print(f"Unique papers (after removing only true duplicates): {unique_count}")
    
    return unique_count, true_duplicates, different_papers

def create_detailed_report():
    """Create a detailed report considering all metadata"""
    unique_count, true_duplicates, different_papers = count_unique_papers()
    
    markdown_content = f"""# Detailed Duplicate Analysis with Full Metadata

## Summary

**Total JSON entries:** 84  
**True duplicates (same title, year, authors):** {len(true_duplicates)} titles with {sum(len(papers) for title, papers in true_duplicates)} total entries  
**Different papers with same title:** {len(different_papers)} titles with {sum(len(papers) for title, papers in different_papers)} total entries  
**Unique papers after removing only true duplicates:** {unique_count}

## Important Finding

"""
    
    if different_papers:
        markdown_content += f"⚠️ **Found {len(different_papers)} cases where the same title appears with different metadata (year/authors).**\n\n"
        markdown_content += "These may be:\n"
        markdown_content += "- Conference vs. journal versions\n"
        markdown_content += "- Extended versions published in different years\n"
        markdown_content += "- Papers with updated author lists\n\n"
        
        markdown_content += "## Papers with Same Title but Different Metadata\n\n"
        
        for title, papers in different_papers:
            markdown_content += f"### {title}\n\n"
            for i, p in enumerate(papers, 1):
                markdown_content += f"**Version {i}:**\n"
                markdown_content += f"- Year: {p['year']}\n"
                markdown_content += f"- Authors: {', '.join(p['authors']) if p['authors'] else 'No authors'}\n"
                markdown_content += f"- URL: {p['detail_url'] if p['detail_url'] else 'No URL'}\n\n"
    
    markdown_content += "## True Duplicates (Identical Metadata)\n\n"
    
    if true_duplicates:
        markdown_content += "These entries have identical title, year, and authors - they are true duplicates:\n\n"
        for title, papers in true_duplicates:
            years = set(p['year'] for p in papers)
            markdown_content += f"- **{title}** ({list(years)[0]}): {len(papers)} identical entries\n"
    else:
        markdown_content += "No true duplicates found.\n"
    
    markdown_content += f"""
## Conclusion

The actual number of unique papers is **{unique_count}**, not 69 as previously calculated.

The comprehensive publication list should contain **{unique_count} papers** to be complete.

Current markdown file has: **69 papers**  
Should have: **{unique_count} papers**  
Difference: **{unique_count - 69} papers**

"""
    
    if unique_count > 69:
        markdown_content += f"⚠️ **The comprehensive list is missing {unique_count - 69} papers!**\n\n"
        markdown_content += "These missing papers are likely the different versions of papers with the same title.\n"
    elif unique_count < 69:
        markdown_content += "✅ **The comprehensive list has all unique papers and possibly some duplicates.**\n"
    else:
        markdown_content += "✅ **The comprehensive list has exactly the right number of unique papers.**\n"
    
    markdown_content += """
---

**Generated:** August 2025  
**Purpose:** Accurate duplicate analysis considering all metadata
"""
    
    with open('Detailed-Duplicate-Analysis.md', 'w') as f:
        f.write(markdown_content)
    
    print(f"\n✅ Created 'Detailed-Duplicate-Analysis.md'")
    return unique_count, different_papers

if __name__ == "__main__":
    unique_count, different_papers = create_detailed_report()
    
    if different_papers:
        print(f"\n⚠️ IMPORTANT: Found papers with same title but different years/authors!")
        print(f"These are likely different versions (conference/journal) and should all be included.")
        print(f"The comprehensive list should have {unique_count} papers, not 69!")